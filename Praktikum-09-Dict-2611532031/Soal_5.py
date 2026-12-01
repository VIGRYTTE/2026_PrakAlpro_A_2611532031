n = int(input())
totals = {}
# X = 5000 + 1 * 1000 # d = 1

for _ in range(n):
    name, nominal = input().split()
#    if nominal == "X":
#        nominal = X
    totals[name] = totals.get(name, 0) + int(nominal)

for name, t in totals.items():
    print(f"{name}: {t}")
print(f"Total cash: {sum(totals.values())}")

top = max(totals, key=totals.get)
print(f"Top contributor: {top} ({totals[top]})")