from sys import stdin,setrecursionlimit

setrecursionlimit(1000000)

# dp[u][c] represents cheapest cost of colouring u's entire subtree given that u itself is assigned c
# runs in O(nk^2) time, there is at most O(nk) states
def dp(u,c,p):
    global memo,k,adjList
    if memo[u][c] is not None:
        return memo[u][c]
    t = c
    for v in adjList[u]:
        if v == p:
            continue
        t += min([dp(v,c2,u) for c2 in range(1,k + 1) if c != c2])
    memo[u][c] = t
    return memo[u][c]

def main():
    global memo,k,adjList
    n,k = map(int,stdin.readline().split())
    if k == 1:
        return 1 if n == 1 else -1
    memo = [[None for _ in range(k + 1)] for i in range(n)]
    adjList = [[] for _ in range(n)]
    for _ in range(n - 1):
        u,v = map(lambda x: int(x) - 1,stdin.readline().split())
        adjList[u].append(v)
        adjList[v].append(u)
    return min(dp(0,c,-1) for c in range(1,k + 1))

if __name__ == "__main__":
    print(main())
