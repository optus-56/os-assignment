from print import print_table
from collections import deque

def round_robin(processes, quantum):
    time = 0
    queue = deque()
    processes.sort(key= lambda x: x[1])

    remaining = {p[0]: p[2] for p in processes}
    arrival = {p[0]: p[1] for p in processes}
    burst = {p[0]: p[2] for p in processes}
    ct = {}

    i = 0
    while len(ct) < len(processes):
        while i < len(processes) and processes[i][1] <= time:
            queue.append(processes[i][0])
            i += 1

        if not queue:
            time += 1
            continue
        
        pid = queue.popleft()
        run = min(quantum, remaining[pid])
        remaining[pid] -= run
        time += run

        while i < len(processes) and processes[i][1] <= time:
            queue.append(processes[i][0])
            i += 1

        if remaining[pid] > 0:
            queue.append(pid)
        else:
            ct[pid] = time

    result = []
    for pid in burst:
        tat = ct[pid] - arrival[pid]
        wt = tat - burst[pid]
        result.append([pid, arrival[pid], burst[pid], ct[pid], tat, wt])

    return result

processes = [
    ("P1", 0, 7),
    ("P2", 2, 4),
    ("P3", 4, 1),
    ("P4", 5, 4),
    ("P5", 6, 6)
]

print_table("Round Robin", round_robin(processes, 2))