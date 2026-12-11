"""Phase 2: working-set admission. Cap in-progress agents so their paused KV fits in memory.

Measured problem (results/pressure_check): request FIFO interleaves every admitted agent.
When the paused agents' KV caches exceed the host-RAM prompt cache, LRU evicts each context
before its agent returns from the tool, so 99% of agent context is recomputed (1-2 GiB cache),
while a cache that holds all of them recomputes 4% and finishes 53% more tasks/s (8 GiB).

Policy: dispatch individual requests in FIFO order on K workers (slots are released during
tool waits, as in fifo_request), but admit a multi-step agent only while the estimated KV of
all in-progress agents fits in the host-RAM prompt cache:
    budget_tokens = cache_ram_bytes / kv_bytes_per_token * safety
GPU slots are not counted: with request-level dispatch a paused agent's slot is reused by the
next request, so only the RAM cache retains paused contexts. (A first version that also
counted the slots admitted ~10 agents at 1 GiB and still recomputed 34% of agent context;
the best fixed cap there was 6. results/raw/p2_ctx2500_*)
safety=1.0 was chosen on that development workload (0.9 admitted 5 at 1 GiB, best was 6).
Each agent is charged its estimated peak context (est_peak_context). Agents are admitted in
arrival order (no overtaking, so large agents are not starved). One agent is always admitted
when none are active. Single-step tasks never pause, so they bypass the cap.

The same class with a fixed cap (fifo_capped, --max-active N) is the tuned-baseline control:
identical dispatching, but the cap ignores memory.
"""
import asyncio
import contextlib
import time

from scheduler.fifo import FifoRequestScheduler

KV_BYTES_PER_TOKEN = 57344  # Qwen2.5-7B, f16 KV: 2 (K,V) x 28 layers x 4 KV heads x 128 dims x 2 B
DEFAULT_TASK_TOKENS = 4096  # charge for agents without an estimate: one full slot


class CappedRequestScheduler(FifoRequestScheduler):
    """Request-level FIFO dispatch plus a cap on in-progress multi-step agents (fixed count)."""
    name = "fifo_capped"

    def __init__(self, k, client, clock, max_active=None, **_):
        super().__init__(k, client, clock)
        if max_active is not None and max_active < 1:
            raise ValueError("max_active must be >= 1")
        self.max_active = max_active
        self.active = {}  # task_id -> charged tokens
        self.waiting = []  # arrival-ordered task_ids waiting for admission
        self.cond = asyncio.Condition()
        self.decisions = []  # one row per admission: for analysis and overhead accounting
        self.decision_s = 0.0

    def charge(self, task):
        return 1

    def fits(self, task_id, cost):
        return self.max_active is None or len(self.active) < self.max_active

    def _admissible(self, task_id, cost):
        t0 = time.perf_counter()
        ok = self.waiting[0] == task_id and (not self.active or self.fits(task_id, cost))
        self.decision_s += time.perf_counter() - t0
        return ok

    @contextlib.asynccontextmanager
    async def task(self, task):
        if len(task["steps"]) <= 1:  # never pauses on a tool: nothing to retain
            yield None
            return
        task_id, cost = task["task_id"], self.charge(task)
        t_arrive = self.clock()
        async with self.cond:
            self.waiting.append(task_id)
            await self.cond.wait_for(lambda: self._admissible(task_id, cost))
            self.waiting.pop(0)
            self.active[task_id] = cost
            self.decisions.append({"task_id": task_id, "t_arrive": round(t_arrive, 4),
                                   "t_admit": round(self.clock(), 4), "charged": cost,
                                   "active_after": len(self.active), "load_after": self.load()})
            self.cond.notify_all()  # the next waiter may also fit
        try:
            yield None
        finally:
            async with self.cond:
                del self.active[task_id]
                self.cond.notify_all()

    def load(self):
        return len(self.active)

    def stats(self):
        return {"policy": self.name, "max_active": self.max_active,
                "admissions": len(self.decisions),
                "peak_active": max((d["active_after"] for d in self.decisions), default=0),
                "decision_overhead_s": round(self.decision_s, 6),
                "decision_overhead_us_per_admission": round(1e6 * self.decision_s / max(1, len(self.decisions)), 2)}


class MemoryAwareScheduler(CappedRequestScheduler):
    """Cap in-progress agents by estimated KV tokens against GPU slots + host-RAM cache."""
    name = "memaware"

    def __init__(self, k, client, clock, gpu_kv_tokens=None, cache_ram_mib=0, safety=1.0,
                 kv_bytes_per_token=KV_BYTES_PER_TOKEN, **_):
        super().__init__(k, client, clock)
        if gpu_kv_tokens is None:
            raise ValueError("memaware needs the server's total KV tokens (n_ctx x slots)")
        self.cache_ram_mib = cache_ram_mib
        self.gpu_kv_tokens = gpu_kv_tokens  # recorded only
        self.budget_tokens = int(cache_ram_mib * 2**20 / kv_bytes_per_token * safety)

    def charge(self, task):
        return int(task.get("est_peak_context") or DEFAULT_TASK_TOKENS)

    def fits(self, task_id, cost):
        return self.load() + cost <= self.budget_tokens

    def load(self):
        return sum(self.active.values())

    def stats(self):
        return {**super().stats(), "budget_tokens": self.budget_tokens, "cache_ram_mib": self.cache_ram_mib,
                "peak_charged_tokens": max((d["load_after"] for d in self.decisions), default=0)}
