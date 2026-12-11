"""Explicit idle-slot placement from the known prefix of each slot's KV state."""
import time


def common_prefix(left, right):
    for index, (a, b) in enumerate(zip(left, right)):
        if a != b:
            return index
    return min(len(left), len(right))


class PrefixPlacement:
    def __init__(self, mode, initial_tokens):
        self.mode = mode
        self.initial_tokens = initial_tokens
        self.cached = {}
        self.events = []

    def choose(self, slots, task_id, clock):
        started = time.perf_counter_ns()
        prompt = self.initial_tokens[task_id]
        choices = []
        eligible = sorted(slots)
        for slot in eligible if self.mode == "score" else eligible[:1]:
            cached, size = self.cached.get(slot, ((), 0))
            gain = common_prefix(cached, prompt)
            loss = size - gain
            choices.append({"slot": slot, "gain": gain, "loss": loss, "score": gain - loss})
        choice = choices[0]
        if self.mode == "score":
            choice = max(choices, key=lambda c: (c["score"], -c["gain"] - c["loss"]))
        self.events.append({"task_id": task_id, "t": clock(), **choice, "candidates": choices,
                            "decision_us": (time.perf_counter_ns() - started) / 1000})
        return choice["slot"]

    async def complete(self, client, req, slot, clock):
        started = time.perf_counter()
        tokens = (self.initial_tokens[req["task_id"]] if req["step"] == 0
                  else await client.tokenize(req["prompt"]))
        req["placement_tokenize_s"] = time.perf_counter() - started if req["step"] else 0
        self.cached.pop(slot, None)
        result = await client.complete(req["prompt"], req["max_tokens"], slot=slot, clock=clock,
                                       collect_tokens=True, **req.get("generation", {}))
        generated = result.pop("generated_token_ids")
        final = result["final"]
        cached_count = final.get("tokens_cached")
        if result["status"] == "ok" and final.get("id_slot") == slot and isinstance(cached_count, int):
            self.cached[slot] = ((tokens + generated)[:cached_count], cached_count)
        return result
