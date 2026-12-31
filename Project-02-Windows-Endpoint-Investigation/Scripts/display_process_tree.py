import csv
from collections import defaultdict

path = "Data/windows_endpoint_events.csv"

with open(path, newline="") as f:
    events = list(csv.DictReader(f))

processes = {}

for event in events:
    if event["EventID"] == "1":
        pid = event["ProcessID"]
        processes[pid] = {
            "name": event["Process"],
            "parent_pid": event["ParentProcessID"],
            "parent_name": event["ParentProcess"],
            "timestamp": event["Timestamp"]
        }

children = defaultdict(list)

for pid, process in processes.items():
    children[process["parent_pid"]].append(pid)

def display(pid, prefix="", last=True):
    process = processes[pid]
    connector = "└── " if last else "├── "

    print(
        prefix + connector +
        f"{process['name']} (PID {pid})"
    )

    child_pids = sorted(
        children.get(pid, []),
        key=lambda child: processes[child]["timestamp"]
    )

    next_prefix = prefix + ("    " if last else "│   ")

    for index, child_pid in enumerate(child_pids):
        display(
            child_pid,
            next_prefix,
            index == len(child_pids) - 1
        )

print("\nWINDOWS ENDPOINT PROCESS TREE")
print("=" * 60)

root_pids = [
    pid for pid, process in processes.items()
    if process["parent_pid"] not in processes
]

for root_pid in sorted(root_pids):
    root = processes[root_pid]
    parent_pid = root["parent_pid"]
    parent_name = root["parent_name"]

    print(f"\n{parent_name} (PID {parent_pid}) [parent not recorded]")
    display(root_pid)

print("\n" + "=" * 60)
print("Note: Missing parent processes are shown as external ancestors.")
