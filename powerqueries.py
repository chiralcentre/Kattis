from sys import stdin,stdout

# code runs in O(n + q) time
n,q = map(int,stdin.readline().split())
adjList = [[] for _ in range(n)]
# tree is rooted at vertex 0, edge exists between u to v if u is parent of v
parents = list(map(lambda x: int(x) - 1,stdin.readline().split()))
for i in range(n - 1):
    adjList[parents[i]].append(i + 1)
queries = {}
for _ in range(q):
    v,p = map(int,stdin.readline().split())
    queries[v - 1] = queries.get(v - 1,[])
    queries[v - 1].append(p)
# a query (v,p) adds to a vertex u the value k = p - (depth(u) - depth(v)), provided that u is in the subtree of v and k > 0
# k = p - (depth(u) - depth(v)) = p + depth(v) - depth(u) = A - depth(u), where A = p + depth(v) and A is a constant per query
# suppose vertex u is reached by three live queries with values A_1,A_2,A_3
# ans[u] = A_1 - depth(u) + A_2 - depth(u) + A_3 - depth(u) = (A_1 + A_2 + A_3) - 3 * depth(u)
ans = [0 for _ in range(n)]
# push two copies into a stack, 1 indexed, both u and -u
# if we encounter u, we know we just entered vertex u
# push -u into the stack, and then push all of u's children into the stack
# if we counter -u, we know we just exited vertex u
depth = [0 for _ in range(n)]
# per-vertex live-query count and sum of A, derived from the parent
C = [0 for _ in range(n)]
S = [0 for _ in range(n)]
# death register, indexed by depth: a query with value A dies at depth A
death_cnt = [0 for _ in range(n)]
death_sum = [0 for _ in range(n)]
frontier = [1]
while frontier:
    u = frontier.pop()
    a = abs(u) - 1
    d = depth[a]
    qs = queries.get(a, ())
    # undo
    if u < 0:
        for p in qs:
            A = p + d
            if A < n:
                death_cnt[A] -= 1
                death_sum[A] -= A
    else:
        frontier.append(-u)
        own_c,own_s = 0,0
        for p in qs:
            A = p + d
            own_c += 1
            own_s += A
            if A < n:
                death_cnt[A] += 1
                death_sum[A] += A
        pc = C[parents[a - 1]] if a else 0
        ps = S[parents[a - 1]] if a else 0
        C[a] = pc + own_c - death_cnt[d]
        S[a] = ps + own_s - death_sum[d]
        ans[a] = S[a] - d * C[a]
        for v in adjList[a]: # no cycles, cycle detection not needed
            depth[v] = depth[a] + 1
            frontier.append(v + 1)
stdout.write(" ".join(str(num) for num in ans))   
