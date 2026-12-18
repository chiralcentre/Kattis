from sys import stdin

def solve():
    n,k = map(int,stdin.readline().split())
    adjList = [[] for _ in range(n)]
    visited = [False for _ in range(n)]
    sign = [None for _ in range(n)]
    offset = [None for _ in range(n)]
    for _ in range(k):
        u,v,w = map(int,stdin.readline().split())
        u -= 1; v -= 1
        adjList[u].append((v,w))
        adjList[v].append((u,w))
    # within each component, root the component at a vertex , set its value as t
    # for other vertices v in the same component a[v] = s * t + d for some s in {+1, -1} and some integer d
    # sign and offset for root is (+1,0)
    # crossing an edge labelled x from (s,d) gives (-s, x - d)
    # perform this labelling in O(n + k) time
    assignments = [None for _ in range(n)]
    for i in range(n):
        if not visited[i]:
            visited[i] = True
            sign[i] = 1
            offset[i] = 0
            frontier = [i]
            L,H = 0,pow(10,18)
            # component_vertices does not contain i
            component_vertices = []
            while frontier:
                u = frontier.pop()
                # sign[u] == 1 -> t + offset[u] >= 0 -> t >= -offset[u]
                # sign[u] == -1 -> -t + offset[u] >= 0 -> t <= offset[v]
                # ensure L <= H at the end of DFS
                if sign[u] == 1:
                    L = max(L,-offset[u])
                else:
                    H = min(H,offset[u])
                for v,w in adjList[u]:
                    if not visited[v]:
                        visited[v] = True
                        sign[v] = -sign[u]
                        offset[v] = w - offset[u]
                        frontier.append(v)
                        component_vertices.append(v)
                    else:
                        # same sign, 2 * sign[u] * t + offset[u] + offset[v] = w
                        if sign[u] == sign[v]: # same sign
                            R = w - offset[u] - offset[v]
                            if R % 2: # assignment not possible if R is odd
                                return "-1"
                            t = R // (2 * sign[u])
                            # conflict found with existing assignment
                            if assignments[i] is not None and t != assignments[i]:
                                return "-1"
                            assignments[i] = t
                        # opposite sign, t terms cancel, offset[u] + offset[v] = w
                        elif offset[u] + offset[v] != w:
                            return "-1"
            # check if assignments[i] has been pinned yet
            if assignments[i] is not None and (not L <= assignments[i] <= H):
                return "-1"
            if assignments[i] is None and L > H:
                return "-1"
            if assignments[i] is None:
                assignments[i] = L
            for u in component_vertices:
                assignments[u] = assignments[i] * sign[u] + offset[u]
    return " ".join(str(num) for num in assignments)
                
print(solve())
