def allocate(blocks, requests, strategy="first"):
    if not blocks or not requests:
        raise ValueError("Blocks and memory requests must not be empty.")
    if any(not isinstance(x, int) or x <= 0 for x in blocks + requests):
        raise ValueError("All block sizes and requests must be positive integers.")
    if strategy not in {"first", "best", "worst"}:
        raise ValueError("Strategy must be first, best or worst.")
    remaining = list(blocks)
    results = []
    for index, size in enumerate(requests, 1):
        candidates = [i for i, free in enumerate(remaining) if free >= size]
        chosen = None
        if candidates:
            if strategy == "first":
                chosen = candidates[0]
            elif strategy == "best":
                chosen = min(candidates, key=lambda i: remaining[i])
            else:
                chosen = max(candidates, key=lambda i: remaining[i])
            remaining[chosen] -= size
        results.append({"request": index, "size": size,
                        "block": chosen + 1 if chosen is not None else None,
                        "status": "Allocated" if chosen is not None else "Not allocated"})
    return {"strategy": strategy, "allocations": results,
            "remaining_blocks": remaining,
            "allocated": sum(x["status"] == "Allocated" for x in results),
            "failed": sum(x["status"] != "Allocated" for x in results)}
