import asyncio
import unittest

from scheduler.resume_priority import ResumePriorityScheduler, AgingResumePriorityScheduler


class Client:
    def __init__(self):
        self.calls = []

    async def complete(self, prompt, max_tokens, **kwargs):
        self.calls.append(prompt)
        if prompt == "error":
            raise RuntimeError("test failure")
        await asyncio.sleep(0)
        return prompt


class ResumePriorityTests(unittest.IsolatedAsyncioTestCase):
    async def ordered(self, cls, aging_s=2, advance=0):
        client, now = Client(), [0.0]
        sched = cls(1, client, lambda: now[0], aging_s=aging_s)
        jobs = []
        for name, step in [("new1", 0), ("new2", 0), ("return1", 1), ("return2", 3)]:
            jobs.append(asyncio.create_task(sched.request(
                {"prompt": name, "max_tokens": 1, "task_id": name, "step": step})))
            await asyncio.sleep(0)
        now[0] = advance
        await sched.start()
        try:
            await asyncio.wait_for(asyncio.gather(*jobs), 2)
            return client.calls, sched.dispatch_decisions
        finally:
            await sched.stop()

    async def test_strict_priority_and_fifo_within_classes(self):
        calls, _ = await self.ordered(ResumePriorityScheduler, advance=100)
        self.assertEqual(calls, ["return1", "return2", "new1", "new2"])

    async def test_priority_before_threshold(self):
        calls, rows = await self.ordered(AgingResumePriorityScheduler, advance=1.9)
        self.assertEqual(calls, ["return1", "return2", "new1", "new2"])
        self.assertEqual(rows[0]["reason"], "resume")

    async def test_aged_new_request_beats_resumes_at_boundary(self):
        calls, rows = await self.ordered(AgingResumePriorityScheduler, advance=2)
        self.assertEqual(calls, ["new1", "new2", "return1", "return2"])
        self.assertTrue(all(r["reason"] == "aged" for r in rows))

    async def test_zero_threshold_recovers_fifo(self):
        calls, _ = await self.ordered(AgingResumePriorityScheduler, aging_s=0)
        self.assertEqual(calls, ["new1", "new2", "return1", "return2"])

    async def test_older_new_request_promoted_ahead_of_fresh_return(self):
        now, client = [0.0], Client()
        sched = AgingResumePriorityScheduler(1, client, lambda: now[0], aging_s=2)
        old = asyncio.create_task(sched.request({"prompt": "old", "max_tokens": 1, "step": 0}))
        await asyncio.sleep(0)
        now[0] = 1.0
        fresh = asyncio.create_task(sched.request({"prompt": "fresh", "max_tokens": 1, "step": 1}))
        await asyncio.sleep(0)
        now[0] = 2.0
        await sched.start()
        try:
            await asyncio.wait_for(asyncio.gather(old, fresh), 2)
            self.assertEqual(client.calls, ["old", "fresh"])
            self.assertEqual([d['reason'] for d in sched.dispatch_decisions], ['aged', 'resume'])
        finally:
            await sched.stop()

    async def test_cancellation_and_client_exception_do_not_kill_worker(self):
        client = Client()
        sched = AgingResumePriorityScheduler(1, client, lambda: 0)
        jobs = []
        for prompt in ("cancel", "error", "after"):
            jobs.append(asyncio.create_task(sched.request({"prompt": prompt, "max_tokens": 1, "step": 0})))
        await asyncio.sleep(0)
        jobs[0].cancel()
        await sched.start()
        try:
            results = await asyncio.wait_for(asyncio.gather(*jobs, return_exceptions=True), 2)
            self.assertEqual(client.calls, ["error", "after"])
            self.assertIsInstance(results[1], RuntimeError)
            self.assertEqual(results[2], "after")
        finally:
            await sched.stop()

    async def test_k_limits_inflight_and_cancelled_inflight_does_not_break_worker(self):
        gate = asyncio.Event()
        class BlockingClient(Client):
            async def complete(self, prompt, max_tokens, **kwargs):
                self.calls.append(prompt)
                await gate.wait()
                return prompt
        client = BlockingClient()
        sched = AgingResumePriorityScheduler(2, client, lambda: 0)
        await sched.start()
        jobs = [asyncio.create_task(sched.request({"prompt": str(i), "max_tokens": 1, "step": 0})) for i in range(5)]
        try:
            for _ in range(5):
                await asyncio.sleep(0)
            self.assertEqual(len(client.calls), 2)
            jobs[0].cancel()
            gate.set()
            await asyncio.wait_for(asyncio.gather(*jobs, return_exceptions=True), 2)
            self.assertEqual(len(client.calls), 5)
        finally:
            gate.set()
            await sched.stop()

    async def test_fixed_admission_cap_is_shared_across_tool_waits(self):
        sched = AgingResumePriorityScheduler(2, Client(), lambda: 0, max_active=1)
        task = lambda n: {"task_id": n, "steps": [{}, {}]}
        entered = asyncio.Event()
        async def second():
            async with sched.task(task("second")):
                entered.set()
        async with sched.task(task("first")):
            waiter = asyncio.create_task(second())
            await asyncio.sleep(0)
            self.assertFalse(entered.is_set())
        await asyncio.wait_for(waiter, 2)
        self.assertTrue(entered.is_set())

    async def test_invalid_configuration_and_missing_step(self):
        for age in (-1, float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                AgingResumePriorityScheduler(1, Client(), lambda: 0, aging_s=age)
        sched = AgingResumePriorityScheduler(1, Client(), lambda: 0)
        with self.assertRaises(ValueError):
            await sched.request({"prompt": "missing", "max_tokens": 1})
