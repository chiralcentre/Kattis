from sys import stdin,stdout
from math import gcd,ceil

# for a given x, let smallest multiple that is repetitive be N
# N = y * (10^k + 1), for some y of length k
# We need x | y * (10^k + 1)
# Let g be the gcd of x and (10^k + 1)
# since m = x / g is coprime to (10^k + 1), the relation collapses to m | y, 10^(k - 1) <= y <= 10^k - 1
# from k = 1 to k = 9, an answer is guaranteed to be found
for _ in range(int(stdin.readline())):
    x = int(stdin.readline())
    for k in range(1,10):
        P = pow(10,k) + 1
        g = gcd(x,P)
        m = x // g
        y_min = ceil(pow(10,k - 1) / m) * m
        if y_min <= P - 2:
            stdout.write(f"{y_min * P}\n")
            break
