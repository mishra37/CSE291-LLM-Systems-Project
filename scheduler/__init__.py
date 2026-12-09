from scheduler.fifo import FifoRequestScheduler, FifoTaskScheduler
from scheduler.memaware import CappedRequestScheduler, MemoryAwareScheduler
from scheduler.resume_priority import ResumePriorityScheduler, AgingResumePriorityScheduler

SCHEDULERS = {s.name: s for s in (FifoRequestScheduler, FifoTaskScheduler,
                                  CappedRequestScheduler, MemoryAwareScheduler,
                                  ResumePriorityScheduler, AgingResumePriorityScheduler)}
