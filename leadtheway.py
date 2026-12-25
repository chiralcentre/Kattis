from sys import stdin,stdout
from heapq import heappush,heappop

INF = pow(10,18)
def modifiedDjikstra(adjList,N,s):
    D = [INF for _ in range(N)]
    P = [-2 for i in range(N)]
    P[s] = s
    D[s] = 0
    PQ = []; heappush(PQ,(0,s))
    while PQ:
        d,u = heappop(PQ)
        if d == D[u]: # check if this is the superior copy
            for v,w in adjList[u]:
                if D[v] > D[u] + w: # can relax
                    D[v] = D[u] + w
                    P[v] = u
                    heappush(PQ,(D[v],v))
                elif D[v] == D[u] + w:
                    P[v] = min(P[v],u)
    return P

# reverse direction of edges, perform Djikstra from D in O(E log N) time
# queries can be answered in O(E log N + Q) time
N,E,S = map(int,stdin.readline().split())
# offset by 1 due to zero indexing
S -= 1
adjList = [[] for _ in range(N)]
for _ in range(E):
    u,v,w = map(int,stdin.readline().split())
    u -= 1; v -= 1
    adjList[v].append((u,w))
ans = modifiedDjikstra(adjList,N,S)
for _ in range(int(stdin.readline())):
    x = int(stdin.readline()) - 1
    stdout.write(f"{ans[x] + 1}\n")
