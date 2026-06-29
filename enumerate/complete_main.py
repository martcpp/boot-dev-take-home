def build_roster(names):
    roster = []
    for rank, name in enumerate(names, start=1):
        roster.append(f"{rank}: {name}")
    return roster