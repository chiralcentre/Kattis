from sys import stdin

# this question reduces to whether we can find L where zero-indexed, s[0 .... L] = s[n - L - 1 ... n - 1]
def solve():
    n = int(stdin.readline())
    s = stdin.readline().strip()
    # p[i] = length of longest string that can be prefix and suffix of s[0 ... i]
    p = [0 for _ in range(n)]
    # k = length of start of s that we are currently reseeing
    k = 0
    for i in range(1,n):
        while k and s[k] != s[i]:
            k = p[k - 1]
        if s[k] == s[i]:
            k += 1
        p[i] = k
    return "YES" if p[n - 1] else "NO"
        
print(solve())
