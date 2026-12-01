# Capstone Report: OS Resource Management Simulator

## 1. Problem Statement
Operating systems coordinate CPU time, memory, disk access and shared resources. This project provides an integrated educational simulator to demonstrate how common resource-management algorithms behave on a common dataset and how their performance can be compared.

## 2. Objectives
- Implement multiple algorithms for CPU, memory and disk management.
- Detect safe and unsafe resource-allocation states using Banker's Algorithm.
- Provide a single menu-driven Python application launched through Bash.
- Record results in machine-readable formats and support repeatable testing.

## 3. System Design
The application is separated into reusable modules:
- `scheduling.py`: process models and CPU scheduling.
- `memory.py`: contiguous memory allocation strategies.
- `deadlock.py`: resource need calculation and safe-sequence search.
- `disk.py`: disk request ordering and head-movement calculation.
- `reporting.py`: JSON, CSV and chart output.
- `cli.py`: application menu, integration, validation and logging.

Input is loaded from `data/sample_input.json`. The CLI calls the relevant module functions, combines their results and stores analysis artifacts in `output/`.

## 4. Algorithms
| Area | Algorithms | Main measure |
|---|---|---|
| CPU | FCFS, non-preemptive SJF, Round Robin | Average waiting and turnaround time |
| Memory | First Fit, Best Fit, Worst Fit | Allocated and failed requests |
| Deadlock | Banker's Algorithm | Safe state and safe sequence |
| Disk | FCFS, SSTF, SCAN | Total head movement |

## 5. Testing
The automated test suite covers normal scheduling, memory allocation, safe and unsafe deadlock states, disk movement, invalid time quantum, invalid strategy and out-of-range disk tracks. Run it with `python -m unittest discover -s tests -v`.

## 6. Analysis
The application runs all algorithms against one common sample dataset. CPU scheduling results are exported to CSV and charted by average waiting time. Memory results compare allocation success counts and remaining block sizes. Disk results compare total head movement. Banker's output identifies whether the sample resource state is safe and reports a safe sequence.

The best algorithm depends on workload characteristics. FCFS is simple but can increase waiting time for short jobs behind long jobs. SJF often lowers average waiting time when burst lengths are known, while Round Robin improves time-sharing responsiveness but can add context-switch overhead (not modelled here). Best Fit may reduce leftover space per allocation, while First Fit is simple; none is universally optimal. SSTF can reduce immediate seek distance but may postpone distant requests. SCAN provides more orderly directional service.

## 7. Limitations and Future Scope
- Scheduling is single-CPU and does not model context-switch cost.
- Memory allocation is a simplified variable-sized block model.
- Disk scheduling uses a fixed disk geometry and one SCAN direction in the integrated sample.
- Future work could add priority scheduling, preemptive SJF, paging, LRU page replacement, resource-request simulation, C-SCAN and interactive charts.

## 8. Conclusion
The project integrates five operating-system resource-management areas in one working Python application with Bash launch support. Modular implementation, common sample input, analysis exports, logging and automated tests make the system suitable for demonstration and further extension.
