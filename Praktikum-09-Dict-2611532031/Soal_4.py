all_ids = input().split()
sent = set(input().split())

print(f"Submited: {len(sent)} students")
print(f"Not submited: {len(set(all_ids) - sent)} students")

for n in all_ids:
    if n not in sent:
        print(n)