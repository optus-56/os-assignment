from print import print_table

def fcfs(processes):
    processes.sort(key=lambda x: x[1])

    time = 0
    result = []

    for pid, at, bt in processes:
        if time < at:
            time = at
        ct = time + bt
        tat = ct - at
        wt = tat - bt
        time = ct
        result.append([pid, at, bt, ct, tat, wt])
    return result

processes = [
    ("P1", 0, 7),
    ("P2", 2, 4),
    ("P3", 4, 1),
    ("P4", 5, 4),
    ("P5", 6, 6)
]

print_table("FCFS", fcfs(processes))