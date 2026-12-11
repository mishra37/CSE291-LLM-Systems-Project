"""FIFO dispatch with cost-based release of idle agent reservations."""
from __future__ import annotations

import asyncio
import contextlib
import math
import time
from collections import deque
from dataclasses import dataclass


# Single-slot L4 medians from docs/phase2_kv_costs.md.
RECOVERY_MS = ((0, 0, 0), (1024, 42, 304), (2048, 78, 641),
               (4096, 150, 1359), (8192, 297, 2910), (16384, 634, 6578))


def release_cost_ms(tokens, ram_hit_rate):
    """Expected extra resume latency over keeping the GPU prefix."""
    tokens = min(max(0, tokens), RECOVERY_MS[-1][0])
    for (lo, ram_lo, cold_lo), (hi, ram_hi, cold_hi) in zip(RECOVERY_MS, RECOVERY_MS[1:]):
        if tokens <= hi:
            fraction = (tokens - lo) / (hi - lo)
            ram = ram_lo + fraction * (ram_hi - ram_lo)
            cold = cold_lo + fraction * (cold_hi - cold_lo)
            return ram_hit_rate * ram + (1 - ram_hit_rate) * cold


@dataclass(eq=False)
class Agent:
    task_id: str
    slot: int | None = None
    deadline: float | None = None
    prefix_tokens: int = 0
    released_at: float | None = None
    call: asyncio.Task | None = None


class AdaptiveScheduler:
    name = "adaptive"

    def __init__(self, k, client, clock, ram_hit_rate=0, fresh_wait_s=None, placement=None):
        if not 0 <= ram_hit_rate <= 1:
            raise ValueError("RAM hit rate must be between 0 and 1")
        self.client, self.clock = client, clock
        self.ram_hit_rate = ram_hit_rate
        if fresh_wait_s is not None and (not math.isfinite(fresh_wait_s) or fresh_wait_s < 0):
            raise ValueError("Fresh wait threshold must be finite and nonnegative")
        self.fresh_wait_s = fresh_wait_s
        self.placement = placement
        self.slots = [None] * k
        self.last_user = [None] * k
        self.queue = deque()
        self.resumes = deque()
        self.calls = set()
        self.events = []

    async def start(self):
        pass

    async def stop(self):
        for queue in (self.queue, self.resumes):
            for _, _, future in queue:
                future.cancel()
        calls = list(self.calls)
        for call in calls:
            call.cancel()
        await asyncio.gather(*calls, return_exceptions=True)

    @contextlib.asynccontextmanager
    async def task(self, task):
        agent = Agent(task["task_id"])
        try:
            yield agent
        finally:
            if agent.call is not None and not agent.call.done():
                agent.call.cancel()
                await asyncio.gather(agent.call, return_exceptions=True)
            if agent.slot is not None:
                self.slots[agent.slot] = None
                agent.slot = None
            self._dispatch()

    def tool_wait(self, agent, delay_s):
        if agent.slot is not None:
            agent.deadline = self.clock() + delay_s
            self._dispatch()

    async def request(self, req, agent):
        req["t_enqueue"] = self.clock()
        agent.deadline = None
        future = asyncio.get_running_loop().create_future()
        if agent.slot is None:
            released = agent.released_at is not None
            req["released_resume"] = released
            queue = self.resumes if released and self.fresh_wait_s is not None else self.queue
            queue.append((req, agent, future))
        else:
            # A returning agent may immediately use the capacity it already owns.
            self._start_call(req, agent, future, agent.slot)
        self._dispatch()
        return await future

    def _dispatch(self):
        while True:
            for queue in (self.queue, self.resumes):
                while queue and queue[0][2].cancelled():
                    queue.popleft()
            if not (self.queue or self.resumes):
                return
            fresh_aged = self.queue and self.fresh_wait_s is not None and (
                self.clock() - self.queue[0][0]["t_enqueue"] >= self.fresh_wait_s)
            queue = self.resumes if self.resumes and not fresh_aged else self.queue
            req, agent, future = queue[0]
            free = [i for i, owner in enumerate(self.slots) if owner is None]
            slot = free[0] if free else None
            if free and self.placement is not None and req["step"] == 0:
                slot = self.placement.choose(free, agent.task_id, self.clock)
            if slot is None:
                slot = self._release_candidate(agent)
                if slot is None:
                    break
            if self.queue and self.resumes:
                self.events.append({"event": "queue_choice", "t": self.clock(),
                                    "task_id": agent.task_id,
                                    "reason": "fresh_aged" if fresh_aged else "resume_priority",
                                    "fresh_wait_s": self.clock() - self.queue[0][0]["t_enqueue"]})
            queue.popleft()
            self._start_call(req, agent, future, slot)

    def _release_candidate(self, waiting):
        started = time.perf_counter_ns()
        now = self.clock()
        reserved = [agent for agent in self.slots if agent.deadline is not None]
        if not reserved:
            return None
        horizon_ms = max(0, min(agent.deadline for agent in reserved) - now) * 1000
        costs = [release_cost_ms(agent.prefix_tokens, self.ram_hit_rate) for agent in reserved]
        owner, cost = min(zip(reserved, costs), key=lambda pair: pair[1])
        release = horizon_ms > cost
        slot = owner.slot
        self.events.append({
            "event": "release" if release else "keep", "t": now,
            "waiting_task": waiting.task_id, "queue_depth": len(self.queue) + len(self.resumes),
            "slot": slot, "owner": owner.task_id, "horizon_ms": horizon_ms,
            "candidates": [{"slot": agent.slot, "owner": agent.task_id,
                            "prefix_tokens": agent.prefix_tokens, "release_cost_ms": estimate}
                           for agent, estimate in zip(reserved, costs)],
            "decision_us": (time.perf_counter_ns() - started) / 1000,
        })
        if release:
            owner.slot = None
            owner.deadline = None
            owner.released_at = now
            return slot
        return None

    def _start_call(self, req, agent, future, slot):
        self.slots[slot] = agent
        agent.slot = slot
        req["t_dispatch"] = self.clock()
        same_owner = self.last_user[slot] is agent
        self.last_user[slot] = agent
        call = asyncio.create_task(self._complete(req, agent, future, slot, same_owner))
        agent.call = call
        self.calls.add(call)
        call.add_done_callback(self.calls.discard)

    async def _complete(self, req, agent, future, slot, same_owner):
        try:
            if self.placement is None:
                result = await self.client.complete(req["prompt"], req["max_tokens"],
                                                    slot=slot, clock=self.clock,
                                                    **req.get("generation", {}))
            else:
                result = await self.placement.complete(self.client, req, slot, self.clock)
            timing = result["final"].get("timings", {})
            if agent.prefix_tokens:
                self.events.append({
                    "event": "resume", "task_id": agent.task_id, "slot": slot,
                    "t": req["t_dispatch"], "queued_s": req["t_dispatch"] - req["t_enqueue"],
                    "released_at": agent.released_at, "prior_prefix_tokens": agent.prefix_tokens,
                    "same_slot_owner": same_owner, "cached_tokens": timing.get("cache_n"),
                    "computed_tokens": timing.get("prompt_n"), "status": result["status"],
                })
            agent.released_at = None
            agent.prefix_tokens = sum(timing.get(key) or 0 for key in
                                      ("prompt_n", "cache_n", "predicted_n"))
            if not future.done():
                future.set_result(result)
        except Exception as exc:
            if not future.done():
                future.set_exception(exc)
