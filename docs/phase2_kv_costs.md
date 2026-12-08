# Phase 2 basis: what it costs to bring an agent's KV cache back

Source: [scripts/kv_microbench.py](../scripts/kv_microbench.py), raw CSVs in
[results/raw/micro_kv/](../results/raw/micro_kv/). One slot, nothing else running,
Qwen2.5-7B Q4_K_M on one L4, median of 3 trials, client wall time.

| Context (tokens) | Keep in GPU | Restore from host RAM | Recompute | Restore from SSD (NVMe) | KV size |
|---:|---:|---:|---:|---:|---:|
| 1,024 | 23 ms | 65 ms | 327 ms | 144 ms | 59 MB |
| 2,048 | 24 ms | 102 ms | 665 ms | 894 ms | 118 MB |
| 4,096 | 26 ms | 176 ms | 1,385 ms | 1,786 ms | 235 MB |
| 8,192 | 28 ms | 325 ms | 2,938 ms | 3,564 ms | 470 MB |
| 16,384 | 34 ms | 668 ms | 6,612 ms | 7,134 ms | 940 MB |

"Restore" includes answering the prompt plus a short suffix. In every restore,
the server recomputed only 1 prompt token, so the restore really reused the KV.

## What this means for the policy

- **Recompute** costs about 0.33 ms per context token, which is about 3,000 tokens/s of prefill.
- **Host RAM restore** costs about 0.04 ms per token, roughly 9× cheaper than recomputing.
- **Keeping the slot** makes resuming nearly free (about 25–40 ms), but the slot sits idle for the whole tool wait.
- **SSD is not worth it here.** From 2k tokens up, restoring from SSD was slower than recomputing,
  on both NVMe and EBS. It only won at 1k tokens, where recomputing is cheap anyway. Phase 2 drops the SSD option.
- **KV memory** is about 57 KB per token, so a 3k-token agent context uses about 170 MB.
  A 1–2 GB RAM cache holds only about 6–12 such contexts, which gives real cache pressure.

So each tool call becomes a two-way choice:

- **Keep:** the slot is idle for the expected tool wait, which costs that wait times
  the chance that other work is queued.
- **Release:** on return, the agent pays about 0.04 ms/token if its context is still in the
  RAM cache, or about 0.33 ms/token if it was evicted, plus any time spent waiting for a slot.

With Phase 1's contexts (1–3k tokens) and 2 s tool waits, releasing costs about 0.1–1 s
while holding wastes 2 s, which is why request FIFO with the RAM cache did well.
Keeping should win when the tool wait is short, the context is long, or the context
would be evicted from a small RAM cache.
Those are the conditions where the Phase 2 policy can beat always-release. With
long tool waits and a large cache it should match always-release. That is an expected
"little benefit" case.

## Server mechanics confirmed

- `id_slot` pins a request to a slot ([runner/llama_client.py](../runner/llama_client.py)).
  "Keeping" a slot is decided in the scheduler: no other request is sent to that slot
  during the tool wait. The server has no reservation call.
- With `--cache-ram N`, a context pushed out of a slot is restored from host RAM on the next
  matching request. In the Phase 1 80-task runs this worked with `id_slot = -1` (any slot):
  the share of agent context recomputed fell from 91% to 13%.

Still to check on the GPU before the policy runs:
1. Eviction order and hit rate when the RAM cache is small (1–2 GB), with many agent contexts.
2. How restore time scales when several slots are decoding at once (the microbenchmark used one slot).
