import asyncio
import contextlib
import unittest

from scheduler.adaptive import AdaptiveScheduler, release_cost_ms


class Client:
    async def complete(self, prompt, max_tokens, *, slot, clock):
        return {"status": "ok", "final": {"id_slot": slot, "timings": {
            "prompt_n": int(prompt), "cache_n": 0, "predicted_n": 0,
        }}}


class AdaptiveSchedulerTests(unittest.IsolatedAsyncioTestCase):
    async def test_resume_priority_yields_to_aged_fresh_request(self):
        for age, preferred in ((0.5, "resume"), (1.0, "fresh")):
            with self.subTest(age=age):
                now = 0.0
                scheduler = AdaptiveScheduler(1, Client(), lambda: now, fresh_wait_s=1)
                async with scheduler.task({"task_id": "fresh"}) as fresh:
                    async with scheduler.task({"task_id": "resume"}) as resume:
                        async with scheduler.task({"task_id": "running"}) as running:
                            await scheduler.request({"prompt": "64", "max_tokens": 1}, running)
                            resume.released_at = 0
                            pending = {
                                agent.task_id: asyncio.create_task(
                                    scheduler.request({"prompt": "64", "max_tokens": 1}, agent))
                                for agent in (fresh, resume)
                            }
                            await asyncio.sleep(0)
                            now = age
                        await asyncio.wait_for(pending[preferred], 1)
                        other = resume if preferred == "fresh" else fresh
                        self.assertFalse(pending[other.task_id].done())
                        self.assertEqual(scheduler.events[0]["task_id"], preferred)
                        pending[other.task_id].cancel()
                        await asyncio.gather(pending[other.task_id], return_exceptions=True)

    async def test_reclaims_cheapest_reservation_and_keeps_the_other(self):
        scheduler = AdaptiveScheduler(2, Client(), lambda: 0)
        async with contextlib.AsyncExitStack() as stack:
            first, second, waiting = [
                await stack.enter_async_context(scheduler.task({"task_id": name}))
                for name in ("first", "second", "waiting")
            ]
            await scheduler.request({"prompt": "4096", "max_tokens": 1}, first)
            await scheduler.request({"prompt": "1024", "max_tokens": 1}, second)
            scheduler.tool_wait(first, 0.5)
            scheduler.tool_wait(second, 0.9)
            await scheduler.request({"prompt": "64", "max_tokens": 1}, waiting)
            self.assertEqual((first.slot, second.slot, waiting.slot), (0, None, 1))
            self.assertEqual(scheduler.events[0]["owner"], "second")

    async def test_short_horizon_preserves_reservation_until_owner_finishes(self):
        scheduler = AdaptiveScheduler(1, Client(), lambda: 0)
        async with scheduler.task({"task_id": "waiting"}) as waiting:
            async with scheduler.task({"task_id": "owner"}) as owner:
                await scheduler.request({"prompt": "4096", "max_tokens": 1}, owner)
                scheduler.tool_wait(owner, 0.05)
                pending = asyncio.create_task(scheduler.request({"prompt": "64", "max_tokens": 1}, waiting))
                await asyncio.sleep(0)
                self.assertFalse(pending.done())
                self.assertEqual(scheduler.events[0]["event"], "keep")
                await scheduler.request({"prompt": "4096", "max_tokens": 1}, owner)
                self.assertFalse(pending.done())
            await asyncio.wait_for(pending, 1)

    def test_release_cost_interpolates_and_weights_host_hits(self):
        self.assertEqual(release_cost_ms(4096, 0), 1359)
        self.assertEqual(release_cost_ms(4096, 1), 150)
        self.assertEqual(release_cost_ms(1536, 1), 60)
        self.assertEqual(release_cost_ms(4096, 0.5), 754.5)
