import asyncio
import unittest

from scheduler import SCHEDULERS
from scheduler.memaware import KV_BYTES_PER_TOKEN


class FakeClient:
    async def complete(self, prompt, max_tokens, slot=-1, clock=None, **_):
        await asyncio.sleep(0.01)
        return {"status": "ok", "text": "x", "final": {}}


def agent(i, tokens=3000, steps=3):
    return {"task_id": f"a{i}", "steps": [{}] * steps, "est_peak_context": tokens}


async def drive(sched, tasks, hold=0.05):
    """Each task: admission, then `hold` seconds of work (a tool wait), recording peak concurrency."""
    clock_start = asyncio.get_event_loop().time()
    state = {"active": 0, "peak": 0, "order": []}

    async def one(task):
        async with sched.task(task):
            state["order"].append(task["task_id"])
            state["active"] += len(task["steps"]) > 1
            state["peak"] = max(state["peak"], state["active"])
            await sched.request({"prompt": "p", "max_tokens": 1})
            await asyncio.sleep(hold)
            state["active"] -= len(task["steps"]) > 1

    await sched.start()
    try:
        await asyncio.gather(*(one(t) for t in tasks))
    finally:
        await sched.stop()
    state["elapsed"] = asyncio.get_event_loop().time() - clock_start
    return state


def make(name, **kw):
    loop = asyncio.get_event_loop()
    return SCHEDULERS[name](4, FakeClient(), loop.time, **kw)


class MemAwareTests(unittest.IsolatedAsyncioTestCase):
    async def test_budget_limits_in_progress_agents(self):
        # 1 GiB cache = 18,724 tokens, 0.9 safety -> 16,851 tokens -> 5 agents of 3,000; GPU slots not counted
        sched = make("memaware", gpu_kv_tokens=16384, cache_ram_mib=1024)
        self.assertEqual(sched.budget_tokens, int(2**30 / KV_BYTES_PER_TOKEN * 0.9))
        state = await drive(sched, [agent(i) for i in range(30)])
        self.assertEqual(state["peak"], 5)
        self.assertEqual(sched.stats()["admissions"], 30)
        self.assertEqual(sched.stats()["peak_active"], 5)

    async def test_large_budget_admits_everyone(self):
        sched = make("memaware", gpu_kv_tokens=16384, cache_ram_mib=8192)
        state = await drive(sched, [agent(i) for i in range(30)])
        self.assertEqual(state["peak"], 30)

    async def test_admission_is_fifo_without_overtaking(self):
        # a big agent at the head blocks smaller ones behind it, so it cannot starve
        sched = make("memaware", gpu_kv_tokens=16384, cache_ram_mib=4000 * KV_BYTES_PER_TOKEN / 2**20, safety=1.0)
        tasks = [agent(0, 3000), agent(1, 3500), agent(2, 500)]
        state = await drive(sched, tasks)
        self.assertEqual(state["order"], ["a0", "a1", "a2"])

    async def test_oversized_agent_still_runs_alone(self):
        sched = make("memaware", gpu_kv_tokens=1000, cache_ram_mib=0)
        state = await drive(sched, [agent(0, 50000), agent(1, 50000)])
        self.assertEqual(state["peak"], 1)
        self.assertEqual(len(state["order"]), 2)

    async def test_single_step_tasks_bypass_the_cap(self):
        sched = make("fifo_capped", max_active=1)
        tasks = [agent(0), agent(1)] + [agent(10 + i, steps=1) for i in range(5)]
        state = await drive(sched, tasks)
        self.assertEqual(state["peak"], 1)
        self.assertEqual(len(state["order"]), 7)
        self.assertEqual(sched.stats()["admissions"], 2)

    async def test_fixed_cap(self):
        sched = make("fifo_capped", max_active=3)
        state = await drive(sched, [agent(i) for i in range(12)])
        self.assertEqual(state["peak"], 3)

    async def test_memaware_requires_server_size(self):
        with self.assertRaises(ValueError):
            make("memaware", cache_ram_mib=1024)


if __name__ == "__main__":
    unittest.main()
