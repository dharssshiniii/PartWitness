import re

title = "Can every job get a part?"
hint = "Enter one job per line followed by compatible part codes. Start with stock, repeating codes for extra units."
sample = """Stock A B C
Pump A B
Valve A
Panel C
Door C D"""


def match(jobs, stock, greedy=False):
    owners = {}

    def assign(job, seen):
        for unit, code in enumerate(stock):
            if unit in seen or code not in jobs[job]:
                continue
            seen.add(unit)
            if unit not in owners or (not greedy and assign(owners[unit], seen)):
                owners[unit] = job
                return True
        return False

    for job in jobs:
        assign(job, set())
    return owners


def analyze(data, ai=False):
    rows = [line.split() for line in data.splitlines() if line.strip()]
    if not 2 <= len(rows) <= 41 or rows[0][0].lower() != "stock" or len(rows[0]) > 61:
        raise ValueError("Start with Stock and up to 60 units, then 1–40 jobs.")
    if any(not re.fullmatch(r"[A-Za-z0-9_-]{1,24}", word) for row in rows for word in row):
        raise ValueError("Use short codes with letters, digits, underscores or hyphens.")
    stock = rows[0][1:]
    jobs = {row[0]: set(row[1:]) for row in rows[1:]}
    if len(jobs) != len(rows)-1 or any(not codes or len(codes)>6 for codes in jobs.values()):
        raise ValueError("Give each job a distinct name and 1–6 compatible codes.")
    owners = match(jobs, stock)
    filled = {job: f"{stock[i]} · unit {i+1}" for i, job in owners.items()}
    waiting = set(jobs) - set(filled)
    group = waiting.copy()
    # Follow compatible units to their current owners until the group stops growing.
    while True:
        codes = set().union(*(jobs[j] for j in group))
        neighbors = [i for i, code in enumerate(stock) if code in codes]
        expanded = group | {owners[i] for i in neighbors}
        if expanded == group:
            break
        group = expanded
    repairs = [c for c in sorted(codes) if len(match(jobs, stock+[c])) > len(owners)]
    return {"Jobs covered": f"{len(owners)} of {len(jobs)}",
            "First fit": len(match(jobs, stock, True)),
            "Allocation": {j: filled.get(j, "Waiting") for j in jobs},
            "Shortage proof": f"{', '.join(sorted(group))} need {len(group)} units. Only {len(neighbors)} fit ({', '.join(sorted(codes))})." if group else "All jobs covered",
            "One extra unit covers another job": " or ".join(repairs) or "No purchase needed"}
