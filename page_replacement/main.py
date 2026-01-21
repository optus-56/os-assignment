# lru
def fifo(pages, frames):
    memory = []
    faults = hits = 0
    
    for page in pages:
        if page in memory:
            hits += 1
        else:
            faults += 1
            if len(memory) < frames:
                memory.append(page)
            else:
                memory.pop(0)
                memory.append(page)
    return faults, hits

# opt
def opt(pages, frames):
    memory = []
    faults = hits = 0

    for i, page in enumerate(pages):
        if page in memory:
            hits += 1
        else:
            faults += 1
            if len(memory) < frames:
                memory.append(page)
            else:
                future = pages[i+1:]
                index = []
                
                for m in memory:
                    if m in future:
                        index.append(future.index(m))
                    else:
                        index.append(float('inf'))
                    
                memory[index.index(max(index))] = page
    
    return faults, hits

# lru
def lru(pages, frames):
    memory = []
    faults = hits = 0

    for page in pages:
        if page in memory: 
            hits += 1
            memory.remove(page)
            memory.append(page)
        else:
            faults += 1
            if len(memory) < frames:
                memory.append(page)
            else:
                memory.pop(0)
                memory.append(page)

    return faults, hits


pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
frames = 3
total = len(pages)

fifo_faults, fifo_hits = fifo(pages, frames)
opt_faults, opt_hits = opt(pages, frames)
lru_faults, lru_hits = lru(pages, frames)



print("\nAlgorithm   Page Faults   Hit Ratio")
print("-----------------------------------")
print(f"FIFO        {fifo_faults:>5}        {fifo_hits/total:.2f}")
print(f"OPT         {opt_faults:>5}        {opt_hits/total:.2f}")
print(f"LRU         {lru_faults:>5}        {lru_hits/total:.2f}")

