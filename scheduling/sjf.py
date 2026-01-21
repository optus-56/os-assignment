from print import print_table

def sjf_non_preemptive(processes):
    time = 0
    compeleted = []
    processes = processes[:]

    while processes:
        ready = [p for p in processes if p[1] <= time]
        if not ready:
            time += 1
            continue
        ready.sort(key=lambda x: x[2])
        p = ready[0]
        processes.remove(p)

        pid, at, bt = p
        ct = time + bt
        tat = ct - at
        wt = tat - bt
        time = ct
        compeleted.append([pid, at, bt, ct, tat, wt])

    return compeleted

def sjf_preemptive(processes):
    n = len(processes)
    remaining = {p[0]: p[2] for p in processes}
    arrival = {p[0]: p[1] for p in processes}
    burst = {p[0]: p[2] for p in processes}

    time = 0
    completed = 0 
    ct = {}

    while completed < n:
        ready = [pid for pid in remaining if arrival[pid] <= time and remaining[pid] > 0]
        if not ready:
            time += 1
            continue
        pid = min(ready, key=lambda x: remaining[x])
        remaining[pid] -= 1
        time += 1
        if remaining[pid] == 0:
            ct[pid] = time
            completed += 1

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

print_table("SJF NON-PREEMPTIVE", sjf_non_preemptive(processes))
print_table("SJF PREEMPTIVE", sjf_preemptive(processes))


