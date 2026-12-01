import csv, json
from pathlib import Path

def write_json(data, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(data, indent=2), encoding="utf-8")

def write_csv(rows, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader(); writer.writerows(rows)

def write_analysis_chart(scheduling, path):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return False
    names = list(scheduling.keys())
    waits = [scheduling[n]["average_waiting"] for n in names]
    plt.figure(figsize=(8, 4.5))
    plt.bar(names, waits)
    plt.title("Average Waiting Time by CPU Scheduling Algorithm")
    plt.xlabel("Algorithm"); plt.ylabel("Average waiting time (time units)")
    plt.tight_layout()
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(path, dpi=150); plt.close()
    return True
