from math import sqrt

# runs in O(sqrt(n)) time
def prime_factor(n):
    factors = []
    while not n%2:
        factors.append(2)
        n //= 2
    for i in range(3,int(sqrt(n)) + 1,2): #n must be odd now
        while not n % i:
            factors.append(i)
            n //= i
    if n > 2: # if n is a prime number > 2
        factors.append(n)
    return factors

f = prime_factor(int(input()))
ans,curr = 1,1
# f is sorted in ascending order
# go down factors in descending order, ignore last smallest factor
for i in range(len(f) - 1,0,-1):
    curr *= f[i]
    ans += curr
print(ans)
