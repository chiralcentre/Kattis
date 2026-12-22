from sys import stdin

def shortest_distance(adjList,s,t):
    frontier = [s]
    visited,D = [False for _ in range(len(adjList))],0
    visited[s] = True
    if s == t:
        return 0
    while frontier:
        new_frontier = []
        D += 1
        for u in frontier:
            for v in adjList[u]:
                if not visited[v]:
                    if v == t:
                        return D
                    new_frontier.append(v)
                    visited[v] = True
        frontier = new_frontier
    return -1

def is_reachable(adjList,frontier,t,D):
    if D == -1:
        return "NO"
    visited,d = [False for _ in range(len(adjList))],0
    for u in frontier:
        visited[u] = True
    while d < D:
        new_frontier = []
        d += 1
        for u in frontier:
            for v in adjList[u]:
                if not visited[v]:
                    new_frontier.append(v)
                    visited[v] = True
        frontier = new_frontier
    return "NO" if visited[t] else "YES"

# find shortest distance from s to t = d
# if multisource BFS from the flyering person up to depth d does not include t, it is possible
# code runs in O(n + m)
n,m = map(int,stdin.readline().split())
adjList = [[] for _ in range(n)]
for _ in range(m):
    a,b = map(lambda x: int(x) - 1,stdin.readline().split())
    adjList[a].append(b)
    adjList[b].append(a)
s,t = map(lambda x: int(x) - 1,stdin.readline().split())
frontier = [int(stdin.readline().strip()) - 1 for _ in range(int(stdin.readline().strip()))]
print(is_reachable(adjList,frontier,t,shortest_distance(adjList,s,t)))
