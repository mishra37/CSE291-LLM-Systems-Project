"""Prefer ready final agent steps within the unchanged host-KV admission budget."""
import asyncio
import contextlib
from collections import deque

from scheduler.memaware import MemoryAwareScheduler


class FinalStepScheduler(MemoryAwareScheduler):
    name = "memaware_final"

    def __init__(self, k, client, clock, **options):
        super().__init__(k, client, clock, **options)
        self.ordinary = deque()
        self.finals = deque()
        self.ready = asyncio.Event()
        self.streak = 0
        self.priority_events = []
        self.priority_completed = set()

    @contextlib.asynccontextmanager
    async def task(self, task):
        task_id = task["task_id"]
        try:
            async with super().task(task) as ticket:
                yield ticket
                if task_id in self.priority_completed:
                    self.priority_events.append({"event": "budget_release", "task_id": task_id,
                                                 "t": self.clock(), "waiting_agents": len(self.waiting)})
        finally:
            self.priority_completed.discard(task_id)

    async def request(self, req, ticket=None):
        req["t_enqueue"] = self.clock()
        future = asyncio.get_running_loop().create_future()
        queue = self.finals if req["step"] > 0 and req["step"] == req["n_steps"] - 1 else self.ordinary
        queue.append((req, future))
        self.ready.set()
        return await future

    def _next(self):
        for queue in (self.ordinary, self.finals):
            while queue and queue[0][1].cancelled():
                queue.popleft()
        if not (self.ordinary or self.finals):
            self.ready.clear()
            return None
        competing = bool(self.ordinary and self.finals)
        prefer_final = bool(self.finals and (not self.ordinary or self.streak < 2))
        queue = self.finals if prefer_final else self.ordinary
        self.streak = self.streak + 1 if competing and prefer_final else 0
        req, future = queue.popleft()
        overtakes = competing and prefer_final and req["t_enqueue"] > self.ordinary[0][0]["t_enqueue"]
        return req, future, overtakes

    async def _worker(self):
        while True:
            await self.ready.wait()
            next_request = self._next()
            if next_request is None:
                continue
            req, future, overtakes = next_request
            req["t_dispatch"] = self.clock()
            if overtakes:
                self.priority_events.append({"event": "priority_dispatch", "task_id": req["task_id"],
                                             "step": req["step"], "t": req["t_dispatch"]})
            try:
                result = await self.client.complete(req["prompt"], req["max_tokens"], clock=self.clock,
                                                    **req.get("generation", {}))
                if not future.done():
                    if overtakes and result["status"] == "ok":
                        self.priority_completed.add(req["task_id"])
                    future.set_result(result)
            except Exception as exc:
                if not future.done():
                    future.set_exception(exc)
