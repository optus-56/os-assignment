def total_movement(head, order):
    pos = head
    move = 0
    for r in order:
        move += abs(r-pos)
        pos = r
    return move

# fcfs
def fcfs(head, queue):
    order = list(queue)
    return order, total_movement(head, order)

# sstf
def sstf(head, queue):
    remaining = list(queue)
    pos = head
    order = []
    while remaining:
        nxt = min(remaining, key=lambda r: (abs(r-pos), r))
        order.append(nxt)
        remaining.remove(nxt)
        pos = nxt
    return order, total_movement(head, order)

# scan
def scan(head, queue, disk_min=0, disk_max=199, direction="up"):
    left = sorted([r for r in queue if r < head])
    right = sorted([r for r in queue if r >= head])

    order = []
    pos = head
    move = 0

    if direction == "up":
        for r in right:
            move += abs(r - pos); pos = r; order.append(r)
        move += abs(disk_max - pos); pos = disk_max
        for r in reversed(left):
            move += abs(r - pos); pos = r; order.append(r)
    else:
        for r in reversed(left):
            move += abs(r - pos); pos = r; order.append(r)
        move += abs(pos - disk_min); pos = disk_min
        for r in right:
            move += abs(r - pos); pos = r; order.append(r)

    return order, move

# cscan
def cscan(head, queue, disk_min=0, disk_max=199, direction="up"):
    left = sorted([r for r in queue if r < head])
    right = sorted([r for r in queue if r >= head])

    order = []
    pos = head
    move = 0

    if direction == "up":
        for r in right:
            move += abs(r - pos); pos = r; order.append(r)
        move += abs(disk_max - pos); pos = disk_max
        move += abs(disk_max - disk_min); pos = disk_min
        for r in left:
            move += abs(r - pos); pos = r; order.append(r)
    else:
        for r in reversed(left):
            move += abs(r - pos); pos = r; order.append(r)
        move += abs(pos - disk_min); pos = disk_min
        move += abs(disk_max - disk_min); pos = disk_max
        for r in reversed(right):
            move += abs(r - pos); pos = r; order.append(r)

    return order, move

# look
def look(head, queue, direction="up"):
    left = sorted([r for r in queue if r < head])
    right = sorted([r for r in queue if r >= head])

    order = []
    pos = head
    move = 0

    if direction == "up":
        for r in right:
            move += abs(r - pos); pos = r; order.append(r)
        for r in reversed(left):
            move += abs(r - pos); pos = r; order.append(r)
    else:
        for r in reversed(left):
            move += abs(r - pos); pos = r; order.append(r)
        for r in right:
            move += abs(r - pos); pos = r; order.append(r)

    return order, move

# clook
def clook(head, queue, direction="up"):
    left = sorted([r for r in queue if r < head])
    right = sorted([r for r in queue if r >= head])

    order = []
    pos = head
    move = 0

    if direction == "up":
        for r in right:
            move += abs(r - pos); pos = r; order.append(r)
        if left:
            move += abs(pos - left[0]); pos = left[0]
            order.append(left[0])
            for r in left[1:]:
                move += abs(r - pos); pos = r; order.append(r)
    else:
        if right:
            move += abs(pos - right[-1]); pos = right[-1]
            order.append(right[-1])
            for r in reversed(right[:-1]):
                move += abs(r - pos); pos = r; order.append(r)


    return order, move

head = 53
queue = [98, 183, 37, 122, 14, 124, 65, 67]

algos = [
    ("FCFS", fcfs),
    ("SSTF", sstf),
    ("SCAN", lambda h,q: scan(h,q,0,199,"up")),
    ("CSCAN", lambda h,q: cscan(h,q,0,199,"up")),
    ("LOOK", lambda h,q: look(h,q,"up")),
    ("CLOOK", lambda h,q: clook(h,q,"up")),
]

print("Algorithm | Order                               | Total Movement")
print("-"*70)
for name, fn in algos:
    order, move = fn(head, queue)
    print(f"{name:9} | {order} | {move}")