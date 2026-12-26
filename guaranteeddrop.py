from sys import stdin

EPSILON = pow(10,-8)
n = int(stdin.readline())
ans = pow(10,18)
for _ in range(n):
    p,r,g = stdin.readline().split()
    p,g = int(p),int(g)
    r = float(r)
    curr,P = 0,1
    for i in range(g):
        term = P * p
        # terminate early if number is too small
        if term < EPSILON:
            break
        curr += term
        P *= (1 - r)
    ans = min(ans,curr)
print(ans)
        
