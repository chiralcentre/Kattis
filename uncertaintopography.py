from sys import stdin

# graph is path by default
route = stdin.readline().strip()
adjSet = {}
for i in range(len(route) - 1):
    if route[i] != route[i + 1]:
        if route[i] not in adjSet:
            adjSet[route[i]] = {route[i + 1]}
        else:
            adjSet[route[i]].add(route[i + 1])
        if route[i + 1] not in adjSet:
            adjSet[route[i + 1]] = {route[i]}
        else:
            adjSet[route[i + 1]].add(route[i])
print("".join(sorted([k for k,v in adjSet.items() if len(v) == 1]))) if adjSet else print(route[0])

