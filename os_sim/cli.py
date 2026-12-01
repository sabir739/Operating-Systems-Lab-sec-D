import json, logging, sys
from pathlib import Path
from .scheduling import Process, fcfs, sjf_non_preemptive, round_robin
from .memory import allocate
from .deadlock import bankers_algorithm
from .disk import fcfs as disk_fcfs, sstf, scan
from .reporting import write_json, write_csv, write_analysis_chart

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "sample_input.json"
OUT = ROOT / "output"
logging.basicConfig(filename=ROOT / "activity.log", level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(message)s")

def load_data(path=DATA):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def run_all(data):
    p = [Process(**x) for x in data["processes"]]
    scheduling = {
        "FCFS": fcfs(p),
        "SJF": sjf_non_preemptive(p),
        "Round Robin": round_robin(p, data["time_quantum"])
    }
    memory = {s: allocate(data["memory_blocks"], data["memory_requests"], s)
              for s in ("first", "best", "worst")}
    d = data["deadlock"]
    deadlock = bankers_algorithm(d["available"], d["allocation"], d["maximum"])
    disk_data = data["disk"]
    disk = {
        "FCFS": disk_fcfs(disk_data["requests"], disk_data["head"], disk_data["size"]),
        "SSTF": sstf(disk_data["requests"], disk_data["head"], disk_data["size"]),
        "SCAN": scan(disk_data["requests"], disk_data["head"], disk_data["size"], "right")
    }
    result = {"scheduling": scheduling, "memory": memory,
              "deadlock": deadlock, "disk": disk}
    OUT.mkdir(exist_ok=True)
    write_json(result, OUT / "analysis.json")
    rows = [{"algorithm": name, "average_waiting": value["average_waiting"],
             "average_turnaround": value["average_turnaround"],
             "makespan": value["makespan"]} for name, value in scheduling.items()]
    write_csv(rows, OUT / "scheduling_comparison.csv")
    chart_created = write_analysis_chart(scheduling, OUT / "scheduling_comparison.png")
    logging.info("Completed full analysis run.")
    return result, chart_created

def print_results(result, chart_created):
    print("\n=== OS RESOURCE MANAGEMENT SIMULATOR ===")
    print("\n[CPU SCHEDULING]")
    for name, value in result["scheduling"].items():
        print(f"{name:12} | Avg waiting: {value['average_waiting']:>6} | "
              f"Avg turnaround: {value['average_turnaround']:>6} | "
              f"Makespan: {value['makespan']}")
    print("\n[MEMORY MANAGEMENT]")
    for name, value in result["memory"].items():
        print(f"{name.title():5} Fit | Allocated: {value['allocated']} | Failed: {value['failed']} "
              f"| Remaining: {value['remaining_blocks']}")
    print("\n[DEADLOCK / BANKER'S ALGORITHM]")
    print("Safe state:", "YES" if result["deadlock"]["safe"] else "NO")
    print("Safe sequence:", " -> ".join(result["deadlock"]["safe_sequence"]) or "None")
    print("\n[DISK SCHEDULING]")
    for name, value in result["disk"].items():
        print(f"{name:5} | Order: {value['order']} | Total head movement: {value['total_movement']}")
    print("\n[OUTPUT]")
    print("Saved output/analysis.json and output/scheduling_comparison.csv")
    print("Chart:", "output/scheduling_comparison.png" if chart_created else
          "not generated (install matplotlib for charts)")
    print("Activity log: activity.log")

def menu():
    print("\n1. Run complete simulation")
    print("2. Run CPU scheduling comparison")
    print("3. Run memory allocation comparison")
    print("4. Run Banker's deadlock safety check")
    print("5. Run disk scheduling comparison")
    print("0. Exit")

def main():
    try:
        data = load_data()
        while True:
            menu()
            choice = input("Select option: ").strip()
            try:
                if choice == "1":
                    result, chart = run_all(data); print_results(result, chart)
                elif choice == "2":
                    p = [Process(**x) for x in data["processes"]]
                    for name, result in {
                        "FCFS": fcfs(p), "SJF": sjf_non_preemptive(p),
                        "Round Robin": round_robin(p, data["time_quantum"])
                    }.items():
                        print(name, "| avg waiting:", result["average_waiting"],
                              "| avg turnaround:", result["average_turnaround"])
                elif choice == "3":
                    for strategy in ("first", "best", "worst"):
                        r = allocate(data["memory_blocks"], data["memory_requests"], strategy)
                        print(strategy.title(), r)
                elif choice == "4":
                    d = data["deadlock"]
                    r = bankers_algorithm(d["available"], d["allocation"], d["maximum"])
                    print("Safe:", r["safe"], "| Sequence:", r["safe_sequence"],
                          "| Unfinished:", r["unfinished"])
                elif choice == "5":
                    d = data["disk"]
                    for name, fn in (("FCFS", disk_fcfs), ("SSTF", sstf), ("SCAN", scan)):
                        r = fn(d["requests"], d["head"], d["size"])
                        print(name, "| order:", r["order"], "| movement:", r["total_movement"])
                elif choice == "0":
                    print("Exiting. Thank you."); break
                else:
                    print("Invalid choice. Enter a number from 0 to 5.")
                    logging.warning("Invalid menu selection: %s", choice)
            except (ValueError, KeyError, TypeError) as exc:
                print("Input/data error:", exc)
                logging.exception("Simulation input error")
    except FileNotFoundError:
        print(f"Sample input not found: {DATA}")
        sys.exit(1)
    except (json.JSONDecodeError, OSError) as exc:
        print("Could not load sample data:", exc)
        sys.exit(1)
