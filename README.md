# OS Resource Management Simulator

A Python + Bash capstone project that simulates core operating-system resource-management techniques in one menu-driven application.

## Features
- CPU scheduling: FCFS, non-preemptive SJF and Round Robin.
- Memory allocation: First Fit, Best Fit and Worst Fit.
- Deadlock avoidance: Banker's Algorithm with safe sequence detection.
- Disk scheduling: FCFS, SSTF and SCAN.
- Analysis exports: JSON results, CSV comparison and a labelled CPU waiting-time chart.
- Input validation, exception handling and timestamped activity logging.
- Automated unit tests using Python's built-in `unittest`.

## Requirements
- Python 3.9 or newer
- Bash (Linux/macOS, or Git Bash/WSL on Windows)
- Optional: `matplotlib` for the chart

## Run

### Linux / macOS
```bash
chmod +x run.sh
./run.sh
```

### Windows
```powershell
py main.py
```
Or use Git Bash:
```bash
bash run.sh
```

Choose option `1` to run the complete simulation. Other menu choices run each module independently.

## Install optional chart dependency
```bash
python -m pip install matplotlib
```
The core simulator and tests work without matplotlib; only chart generation is skipped.

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Input data
Edit `data/sample_input.json` to change processes, memory blocks/requests, Banker's matrices, disk requests, disk size and Round Robin quantum. Input conventions:
- Arrival times are zero-based and burst times are positive.
- Memory values are positive integer units.
- Banker's matrices use one row per process and one column per resource type.
- Disk tracks are in the range `0` through `disk.size - 1`.

## Generated files
Running the full simulation creates:
- `output/analysis.json` — complete structured results.
- `output/scheduling_comparison.csv` — CPU scheduling metrics.
- `output/scheduling_comparison.png` — average waiting-time chart, if matplotlib is installed.
- `activity.log` — application activity and errors.

## Project structure
```text
os_resource_management_simulator/
├── main.py
├── run.sh
├── os_sim/
│   ├── scheduling.py
│   ├── memory.py
│   ├── deadlock.py
│   ├── disk.py
│   ├── reporting.py
│   └── cli.py
├── data/sample_input.json
├── tests/test_simulator.py
├── docs/REPORT.md
├── screenshots/terminal_demo.png
└── output/                 # generated results
```

## GitHub upload
1. Extract the ZIP.
2. Create a new empty GitHub repository.
3. Upload the extracted project files, or run:
```bash
git init
git add .
git commit -m "Add OS resource management simulator capstone"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the remote URL with your own repository URL.

## Notes on interpretation
- SJF is non-preemptive.
- Round Robin uses the configured time quantum.
- SCAN moves to the end of the disk in the selected direction when requests exist on the opposite side.
- Banker's Algorithm checks whether all processes can finish in a safe order.
- This is an educational simulation; it does not change real operating-system settings or allocate actual system resources.
