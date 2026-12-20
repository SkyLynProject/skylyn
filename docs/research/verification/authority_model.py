"""Finite-state research model of asynchronous takeover. Python 3, stdlib only.

Scope: one actor, one pending result, at most two authority changes.
No native in-flight effects, task/resource concurrency, or game code modeled.
Enumerates every reachable state in this finite abstraction.
"""
from collections import deque
from dataclasses import dataclass

MAX_EPOCH = 2

@dataclass(frozen=True)
class State:
    enabled: bool = True
    epoch: int = 0
    pending: int = -1
    violation: bool = False

def transitions(s, mode):
    if s.violation:
        return
    if s.enabled and s.pending == -1:
        yield "start analysis", State(s.enabled, s.epoch, s.epoch)
    if s.epoch < MAX_EPOCH:
        yield "toggle authority", State(not s.enabled, s.epoch + 1, s.pending)
    if s.pending != -1:
        admit = (mode == "none" or
                 (mode == "boolean" and s.enabled) or
                 (mode == "epoch" and s.enabled and s.pending == s.epoch))
        bad = admit and (not s.enabled or s.pending != s.epoch)
        yield ("deliver result: " + ("admit" if admit else "reject"),
               State(s.enabled, s.epoch, -1, bad))

def explore(mode):
    initial = State()
    paths = {initial: ()}
    queue = deque([initial])
    bad = []
    valid_admission = False
    while queue:
        s = queue.popleft()
        if s.violation:
            bad.append(paths[s])
            continue
        for event, nxt in transitions(s, mode):
            if event == "deliver result: admit" and not nxt.violation:
                valid_admission = True
            if nxt not in paths:
                paths[nxt] = paths[s] + (event,)
                queue.append(nxt)
    return len(paths), min(bad, key=len) if bad else None, valid_admission

if __name__ == "__main__":
    print("Finite authority model; MAX_EPOCH=2; one pending result.")
    for mode in ("none", "boolean", "epoch"):
        count, counterexample, valid = explore(mode)
        print(f"{mode}: states={count}; violation={counterexample is not None}; valid_admission={valid}")
        if counterexample:
            print("  counterexample:", " -> ".join(counterexample))
        assert valid
        assert (counterexample is None) == (mode == "epoch")
    print("Model expectations satisfied. No claim about a host implementation.")
