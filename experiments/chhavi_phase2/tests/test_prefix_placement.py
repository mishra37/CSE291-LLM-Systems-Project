import unittest

from scheduler.adaptive import AdaptiveScheduler
from scheduler.fifo import FifoRequestScheduler, FifoTaskScheduler
from scheduler.prefix import PrefixPlacement


class Client:
    async def complete(self, prompt, max_tokens, *, slot, clock, collect_tokens):
        return {"status": "ok", "generated_token_ids": [9, 10],
                "final": {"id_slot": slot, "tokens_cached": 4}}


class PrefixPlacementTests(unittest.IsolatedAsyncioTestCase):
    async def test_all_schedulers_route_first_step_by_gain_minus_loss(self):
        for scheduler_type in (FifoRequestScheduler, FifoTaskScheduler, AdaptiveScheduler):
            with self.subTest(scheduler=scheduler_type.name):
                for mode, expected in (("score", 1), ("first_free", 0)):
                    placement = PrefixPlacement(mode, {"new": [1, 2, 3]})
                    # Slot 0 matches more but would also overwrite three tokens.
                    placement.cached = {0: ([1, 2, 3, 4, 5, 6], 6), 1: ([1, 2], 2)}
                    scheduler = scheduler_type(2, Client(), lambda: 0, placement=placement)
                    await scheduler.start()
                    try:
                        async with scheduler.task({"task_id": "new"}) as ticket:
                            request = {"task_id": "new", "step": 0, "prompt": "new", "max_tokens": 2}
                            result = await scheduler.request(request, ticket)
                        self.assertEqual(result["final"]["id_slot"], expected)
                        self.assertEqual(placement.cached[expected], ([1, 2, 3, 9], 4))
                    finally:
                        await scheduler.stop()

    def test_tie_prefers_smaller_cache_then_slot_number(self):
        placement = PrefixPlacement("score", {"new": [1, 2]})
        placement.cached = {0: ([1, 8], 2)}
        self.assertEqual(placement.choose([2, 0, 1], "new", lambda: 0), 1)
