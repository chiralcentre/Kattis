INF = float("inf")

def solve(s,r):
    ls,lr = s % 10, r % 10
    # D[i][j] = smallest number of rallies to get to (i,j) on score board
    D = [[INF for j in range(10)] for i in range(10)]
    D[ls][lr] = 0
    frontier = [(ls,lr)]
    while frontier:
        new_frontier = []
        for x,y in frontier:
            a,b = (x + 1) % 10,(y + 1) % 10
            # server wins
            if D[a][y] > D[x][y] + 1:
                new_frontier.append((a,y))
                D[a][y] = D[x][y] + 1
            # receiver wins
            if D[b][x] > D[x][y] + 1:
                new_frontier.append((b,x))
                D[b][x] = D[x][y] + 1
            if D[6][7] != INF:
                return D[6][7]
        frontier = new_frontier
    return D[6][7]

print(solve(*map(int,input().split())))
