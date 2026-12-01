def _validate(requests, head, disk_size):
    if disk_size <= 0 or not 0 <= head < disk_size:
        raise ValueError("Disk size must be positive and head must be within disk bounds.")
    if any(not isinstance(x, int) or x < 0 or x >= disk_size for x in requests):
        raise ValueError("Every disk request must be within disk bounds.")

def fcfs(requests, head, disk_size=200):
    _validate(requests, head, disk_size)
    order = list(requests)
    return _result("FCFS", order, head)

def sstf(requests, head, disk_size=200):
    _validate(requests, head, disk_size)
    pending, current, order = list(requests), head, []
    while pending:
        nxt = min(pending, key=lambda x: (abs(x-current), x))
        order.append(nxt); pending.remove(nxt); current = nxt
    return _result("SSTF", order, head)

def scan(requests, head, disk_size=200, direction="right"):
    _validate(requests, head, disk_size)
    if direction not in {"left", "right"}:
        raise ValueError("Direction must be left or right.")
    left = sorted([x for x in requests if x < head])
    right = sorted([x for x in requests if x >= head])
    if direction == "right":
        order = right + ([disk_size-1] if left else []) + list(reversed(left))
    else:
        order = list(reversed(left)) + ([0] if right else []) + right
    return _result("SCAN", order, head)

def _result(name, order, head):
    movement, current = 0, head
    for track in order:
        movement += abs(track-current); current = track
    return {"algorithm": name, "order": order, "total_movement": movement}
