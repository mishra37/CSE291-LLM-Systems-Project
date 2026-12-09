"""Request dispatch by resume priority, optionally with age-based promotion.

No slot pinning: tool waits release request capacity. Admission optionally uses
the same fixed agent cap as fifo_capped; it does not estimate memory itself.
"""
import asyncio
from collections import deque
import math
import time

from scheduler.memaware import CappedRequestScheduler


class ResumePriorityScheduler(CappedRequestScheduler):
    """Returning steps first, FIFO within each class; no aging (ablation)."""
    name = "resume_priority"
    uses_aging = False

    def __init__(self, k, client, clock, max_active=None, aging_s=2.0, **kwargs):
        if k < 1:
            raise ValueError("K must be positive")
        if not math.isfinite(aging_s) or aging_s < 0:
            raise ValueError("aging_s must be finite and nonnegative")
        super().__init__(k, client, clock, max_active=max_active, **kwargs)
        self.aging_s = aging_s if self.uses_aging else None
        self.ready = asyncio.Condition()
        self.new_requests, self.resumes = deque(), deque()
        self.sequence = 0
        self.dispatch_decisions = []
        self.dispatch_overhead_s = 0.0

    async def request(self, req, ticket=None):
        if not isinstance(req.get("step"), int) or req["step"] < 0:
            raise ValueError("resume priority requires a nonnegative request step")
        future = asyncio.get_running_loop().create_future()
        async with self.ready:
            req["t_enqueue"] = self.clock()
            entry = (self.sequence, req, future)
            self.sequence += 1
            (self.resumes if req["step"] > 0 else self.new_requests).append(entry)
            self.ready.notify()
        return await future

    def _select(self, now):
        # Cancellation never consumes server capacity. FIFO heads suffice for
        # age promotion because enqueue times are monotonic within each class.
        for queue in (self.new_requests, self.resumes):
            while queue and queue[0][2].done():
                queue.popleft()
        heads = [q for q in (self.new_requests, self.resumes) if q]
        if not heads:
            return None
        oldest = min(heads, key=lambda q: q[0][0])
        if self.aging_s is not None and now - oldest[0][1]["t_enqueue"] >= self.aging_s:
            chosen, reason = oldest, "aged"
        elif self.resumes:
            chosen, reason = self.resumes, "resume"
        else:
            chosen, reason = self.new_requests, "new"
        return chosen.popleft(), reason

    async def _worker(self):
        while True:
            async with self.ready:
                while True:
                    await self.ready.wait_for(lambda: self.new_requests or self.resumes)
                    started = time.perf_counter()
                    selected = self._select(self.clock())
                    if selected is not None:
                        (_, req, future), reason = selected
                        req["t_dispatch"] = self.clock()
                        self.dispatch_decisions.append({
                            "task_id": req.get("task_id", ""), "step": req["step"],
                            "reason": reason, "t_enqueue": req["t_enqueue"],
                            "t_dispatch": req["t_dispatch"],
                            "queue_s": req["t_dispatch"] - req["t_enqueue"],
                            "new_waiting": len(self.new_requests), "resumes_waiting": len(self.resumes)})
                    self.dispatch_overhead_s += time.perf_counter() - started
                    if selected is not None:
                        break
            try:
                result = await self.client.complete(req["prompt"], req["max_tokens"],
                    clock=self.clock, **req.get("generation", {}))
            except asyncio.CancelledError:
                future.cancel()
                raise
            except Exception as exc:
                if not future.done():
                    future.set_exception(exc)
            else:
                if not future.done():
                    future.set_result(result)

    async def stop(self):
        for worker in self.workers:
            worker.cancel()
        await asyncio.gather(*self.workers, return_exceptions=True)
        for queue in (self.new_requests, self.resumes):
            for _, _, future in queue:
                future.cancel()
            queue.clear()

    def stats(self):
        return {**super().stats(), "aging_s": self.aging_s,
                "dispatches": len(self.dispatch_decisions),
                "aged_dispatches": sum(d["reason"] == "aged" for d in self.dispatch_decisions),
                "dispatch_decision_overhead_s": self.dispatch_overhead_s}


class AgingResumePriorityScheduler(ResumePriorityScheduler):
    """Oldest aged request first; otherwise resume first, then new requests."""
    name = "resume_priority_aging"
    uses_aging = True
