import asyncio
import unittest

from scheduler.final_step import FinalStepScheduler


class FinalStepTests(unittest.IsolatedAsyncioTestCase):
    async def test_two_final_steps_then_oldest_ordinary_request(self):
        scheduler = FinalStepScheduler(4, None, lambda: 10, gpu_kv_tokens=16384, cache_ram_mib=1024)
        loop = asyncio.get_running_loop()
        for index in range(2):
            scheduler.ordinary.append(({"task_id": f"ordinary{index}", "t_enqueue": index}, loop.create_future()))
        for index in range(3):
            scheduler.finals.append(({"task_id": f"final{index}", "t_enqueue": index + 3}, loop.create_future()))
        order = [scheduler._next() for _ in range(5)]
        self.assertEqual([request["task_id"] for request, _, _ in order],
                         ["final0", "final1", "ordinary0", "final2", "ordinary1"])
        self.assertEqual([overtook for _, _, overtook in order], [True, True, False, True, False])
