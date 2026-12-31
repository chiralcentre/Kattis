from sys import stdin

INF = float("inf")
# any two vectors which are linearly independent can span the whole of R^2
# cheapest vector must be in some optimal pair
# compare the cheapest vector with every other vector
# two linear scans, O(N) time
def solve():
    N = int(stdin.readline())
    points = [tuple(map(int,stdin.readline().split())) for _ in range(N)]
    # find cheapest vector
    C,idx = INF,None
    for i in range(N):
        if points[i][0] < C:
            C = points[i][0]
            idx = i
    c,x,y = points[idx]
    best = INF
    for i in range(N):
        if i == idx:
            continue
        c2,x2,y2 = points[i]
        # if x2 / x = y2 / y -> x2 * y = y2 * x, the two vectors are linearly dependent
        if x2 * y != y2 * x:
            best = min(best,c + c2)
    return "IMPOSSIBLE" if best == INF else str(best)

print(solve())
