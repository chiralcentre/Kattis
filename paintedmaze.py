from sys import stdin

INF = pow(10,18)
movements = [(-1,0),(0,1),(1,0),(0,-1)]
def possiblepositions(i,j,r,c,grid):
    return [(i+x,j+y) for x,y in movements if i + x in range(r) and j + y in range(c) and grid[i + x][j + y] != 0]

def solve():
    r,c,k,s = map(int,stdin.readline().split())
    grid = [list(map(int,stdin.readline().split())) for _ in range(r)]
    # all of the special colour cells of the same colour are merged into a single supervertex                                                          
    offset = {int(stdin.readline()): i for i in range(s)}
    # there will be r * c + s indices in the adjacency list
    # generate adjacency list in O(rc) time
    adjList = [[] for _ in range(r * c + s)]
    for i in range(r):
        for j in range(c):
            if grid[i][j] != 0:
                u = i * c + j if grid[i][j] not in offset else r * c + offset[grid[i][j]]
                for x,y in possiblepositions(i,j,r,c,grid):
                    v = x * c + y if grid[x][y] not in offset else r * c + offset[grid[x][y]]
                    if u != v: # not the same special colour
                        adjList[u].append((v,int(grid[i][j] != grid[x][y])))
    S = 0 if grid[0][0] not in offset else r * c + offset[grid[0][0]]
    E = r * c - 1 if grid[r - 1][c - 1] not in offset else r * c + offset[grid[r - 1][c - 1]]
    s1,s2 = [S],[]
    D = [INF for _ in range(r * c + s)]
    D[S] = 0
    # perform 0-1 BFS using two stacks in O(rc) time
    while s1 or s2:
        if not s1:
            s1,s2 = s2,s1
        u = s1.pop()
        if u == E:
            return D[u]
        for v,w in adjList[u]:
            if D[v] > D[u] + w:
                D[v] = D[u] + w
                if w == 0:
                    s1.append(v)
                else:
                    s2.append(v)
    return -1

print(solve())
