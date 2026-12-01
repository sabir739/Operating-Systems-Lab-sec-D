from dataclasses import dataclass
from typing import List, Dict

@dataclass
class Process:
    pid: str
    arrival: int
    burst: int

def _validate(processes):
    if not processes:
        raise ValueError("At least one process is required.")
    seen = set()
    for p in processes:
        if not p.pid or p.pid in seen:
            raise ValueError("Process IDs must be non-empty and unique.")
        seen.add(p.pid)
        if p.arrival < 0 or p.burst <= 0:
            raise ValueError("Arrival must be >= 0 and burst must be > 0.")

def _metrics(rows):
    n = len(rows)
    return {
        "processes": rows,
        "average_waiting": round(sum(x["waiting"] for x in rows) / n, 2),
        "average_turnaround": round(sum(x["turnaround"] for x in rows) / n, 2),
        "makespan": max(x["completion"] for x in rows)
    }

def fcfs(processes: List[Process]) -> Dict:
    _validate(processes)
    clock, rows = 0, []
    for p in sorted(processes, key=lambda x: (x.arrival, x.pid)):
        start = max(clock, p.arrival)
        completion = start + p.burst
        rows.append({"pid": p.pid, "start": start, "completion": completion,
                     "waiting": start-p.arrival, "turnaround": completion-p.arrival})
        clock = completion
    return _metrics(rows)

def sjf_non_preemptive(processes: List[Process]) -> Dict:
    _validate(processes)
    pending = list(processes)
    clock, rows = 0, []
    while pending:
        ready = [p for p in pending if p.arrival <= clock]
        if not ready:
            clock = min(p.arrival for p in pending)
            ready = [p for p in pending if p.arrival <= clock]
        p = min(ready, key=lambda x: (x.burst, x.arrival, x.pid))
        pending.remove(p)
        start, completion = clock, clock + p.burst
        rows.append({"pid": p.pid, "start": start, "completion": completion,
                     "waiting": start-p.arrival, "turnaround": completion-p.arrival})
        clock = completion
    return _metrics(rows)

def round_robin(processes: List[Process], quantum: int) -> Dict:
    _validate(processes)
    if quantum <= 0:
        raise ValueError("Time quantum must be greater than zero.")
    ordered = sorted(processes, key=lambda x: (x.arrival, x.pid))
    remaining = {p.pid: p.burst for p in ordered}
    first_start, completion, ready = {}, {}, []
    clock, i = 0, 0
    while i < len(ordered) or ready:
        if not ready and i < len(ordered) and clock < ordered[i].arrival:
            clock = ordered[i].arrival
        while i < len(ordered) and ordered[i].arrival <= clock:
            ready.append(ordered[i]); i += 1
        if not ready:
            continue
        p = ready.pop(0)
        first_start.setdefault(p.pid, clock)
        run = min(quantum, remaining[p.pid])
        clock += run
        remaining[p.pid] -= run
        while i < len(ordered) and ordered[i].arrival <= clock:
            ready.append(ordered[i]); i += 1
        if remaining[p.pid] > 0:
            ready.append(p)
        else:
            completion[p.pid] = clock
    rows = []
    for p in ordered:
        tat = completion[p.pid] - p.arrival
        rows.append({"pid": p.pid, "start": first_start[p.pid],
                     "completion": completion[p.pid], "waiting": tat-p.burst,
                     "turnaround": tat})
    return _metrics(rows)
