def print_table(title, data):
    print(f"\n{title}")
    print("PID AT  BT  CT  TAT  WT")
    for row in data:
        print("{:>2} {:>3} {:>3} {:>3} {:>4} {:>3}".format(*row))
    avg_tat = sum(r[4] for r in data) / len(data)
    avg_wt = sum(r[5] for r in data) / len(data)
    print(f"Average Turnaround Time = {avg_tat:.2f}")
    print(f"Average Waiting Time = {avg_wt:.2f}")

