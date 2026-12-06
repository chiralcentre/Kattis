from sys import stdin,stdout

def get_subset_sums(multiset):
    sums = {0}
    for num in multiset:
        sums |= {s + num for s in sums}
    return sorted(sums)

n = int(stdin.readline())
neighbours = list(map(lambda x: int(x) - 1, stdin.readline().split()))
adjSet = [set() for _ in range(n)]
for u in range(n):
    adjSet[u].add(neighbours[u])
    adjSet[neighbours[u]].add(u)
# perform DFS to find sizes of all connected components in O(n) time
visited = [False for _ in range(n)]
component_sizes = []
for i in range(n):
    if not visited[i]:
        visited[i] = True
        size = 1
        frontier = [i]
        while frontier:
            u = frontier.pop()
            for v in adjSet[u]:
                if not visited[v]:
                    size += 1
                    visited[v] = True
                    frontier.append(v)
        component_sizes.append(size)
# find set of unique subset sums of multiset component_sizes in O(n^2) time
# note it is only O(n^2) time because the values sum to n, so that temporary set at each step has a maximum of n unique values
subset_sums = get_subset_sums(component_sizes)
stdout.write(f"{len(subset_sums)}\n")
stdout.write(" ".join(str(num) for num in subset_sums))
