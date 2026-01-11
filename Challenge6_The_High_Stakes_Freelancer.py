def maximize_freelance_profit(deadlines, profits):
    n = len(deadlines)
    jobs = list(zip(deadlines, profits)) #the format to show deadline with profit for a job
    # Sorting jobs by profit descending
    jobs.sort(key=lambda x: x[1], reverse=True)
    # DisjointSetUnion setup
    max_deadline = max(deadlines)
    parent = list(range(max_deadline + 1))
    def find(slot):
        if parent[slot] != slot:
            parent[slot] = find(parent[slot])
        return parent[slot]
    def union(u, v):
        parent[u] = v
    total_jobs = 0
    total_profit = 0
    # Scheduling jobs
    for deadline, profit in jobs:
        available_slot = find(deadline)
        if available_slot > 0:
            union(available_slot, available_slot - 1)
            total_jobs += 1
            total_profit += profit

    return [total_jobs, total_profit]
print(maximize_freelance_profit([4,1,1,1],[20,30,40,50]))