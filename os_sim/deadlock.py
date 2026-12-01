def bankers_algorithm(available, allocation, maximum):
    n = len(allocation)
    if n == 0 or len(maximum) != n or len(available) == 0:
        raise ValueError("Provide matching non-empty allocation and maximum matrices.")
    m = len(available)
    if any(len(row) != m for row in allocation + maximum):
        raise ValueError("Every process row must match the resource vector length.")
    if any(v < 0 for v in available):
        raise ValueError("Resource counts cannot be negative.")
    if any(v < 0 for row in allocation + maximum for v in row):
        raise ValueError("Matrix values cannot be negative.")
    if any(allocation[i][j] > maximum[i][j] for i in range(n) for j in range(m)):
        raise ValueError("Allocation cannot exceed maximum claim.")
    need = [[maximum[i][j]-allocation[i][j] for j in range(m)] for i in range(n)]
    work = available[:]
    finish = [False] * n
    sequence = []
    changed = True
    while changed:
        changed = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                work = [work[j]+allocation[i][j] for j in range(m)]
                finish[i] = True
                sequence.append(f"P{i}")
                changed = True
    return {"safe": all(finish), "safe_sequence": sequence if all(finish) else [],
            "need": need, "unfinished": [f"P{i}" for i, done in enumerate(finish) if not done]}
