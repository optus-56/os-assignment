from print import print_table

def priority_scheduling(processes):
    time = 0
    completed = []
    processes = processes[:]

    while processes:
        ready = [p for p in processes if p[1] <= time]
        if not ready:
            time += 1
            continue
        ready.sort(key=lambda x: x[3])
        p=ready[0]
        processes.remove(p)

        pid, at, bt, pr = p 
        ct = time + bt
        tat = ct - at
        wt = tat - bt
        time = ct
        completed.append([pid, at, bt, ct, tat, wt])

    return completed

processes = [
    ("P1", 0, 7, 2),
    ("P2", 2, 4, 1),
    ("P3", 4, 1, 3),
    ("P4", 5, 4, 2),
    ("P5", 6, 6, 4)
]

print_table("Priority Scheduling", priority_scheduling(processes))
