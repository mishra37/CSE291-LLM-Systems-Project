from scheduler.fifo import FifoRequestScheduler, FifoTaskScheduler
from scheduler.memaware import CappedRequestScheduler, MemoryAwareScheduler

SCHEDULERS = {s.name: s for s in (FifoRequestScheduler, FifoTaskScheduler,
                                  CappedRequestScheduler, MemoryAwareScheduler)}
