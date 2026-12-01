schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

#6a
busiest = max(schedule, key=lambda d: len(schedule[d]))
print(f"Busiest day: {busiest} ({len(schedule[busiest])} courses)")

#6b
course = input()
count = sum(1 for c in schedule.values() if course in c)
print(f"{course}: {count} days")