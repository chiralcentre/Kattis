from sys import stdin

class UnionFind:
    def __init__(self,N):
        self.p = [i for i in range(N)]
        self.rank = [0 for i in range(N)]
        self.setSize = [1 for i in range(N)]
        self.numSets = N

    def findSet(self,j):
        if self.p[j] == j:
            return j
        else:
            self.p[j] = self.findSet(self.p[j])
            return self.p[j]

    def isSameSet(self,i,j):
        return self.findSet(i) == self.findSet(j)

    def unionSet(self,i,j):
        if not self.isSameSet(i,j):
            x,y = self.findSet(i),self.findSet(j)
            # invariant: rank(x) <= rank(y)
            if self.rank[x] > self.rank[y]:
                x,y = y,x
            self.p[x] = y
            if self.rank[x] == self.rank[y]:
                self.rank[y] += 1
            self.setSize[y] += self.setSize[x]
            self.numSets -= 1

    def sizeOfSet(self,i):
        return self.setSize[self.findSet(i)]
    
# Invariant: for everyone except me, b + p is constant
# Competitor i has a hard ceiling of b_i + p_i, but my ceiling would be b_u + (every shake I ever hold)
# Define the roust condition in terms of (c,r): shakes drank and rousts done
# To beat competitor i while competitor i still has shakes left, b_u + c > b_i + c + r -> b_u - b_i > r
# To beat competitor i while competitor i no longer has any shakes left, b_u + c > b_i + p_i
# The first inequality implies that against someone with shakes left, drinking is not useful; however, if I roust someone else, my edge erodes
# The second inequality implies that against someone with no shakes left, only my drinking matters, and once c > b_i + p_i - b_u, this condition holds true forever
# This means that anyone with b_i >= b_u never contributes a single shake
# Beating someone with b_i >= b_u requires c > p_i + (b_i - b_u) >= p_i, so by the time we can roust them, they have used up their shakes
# Hence, all drinking should be deferred to the very end, as every sip erodes the edge for the first case, and the second case is time independent
# Every weak competitor with b_i < b_u is guaranteed to be rousted, so long as the weak competitor with the largest number of shakes is rousted in the first action
# Answer = number of weak competitors + number of strong competitors I can reach
# The second term is dependent on C, which is my final shake total
# Hence, this problem can be reduced to maximising C
# From earlier steps, the optimal algorithm is to run a series of rousts in actions 1 to k with no gaps, drink everything, and sweep up whoever's left
# Competitor i rousted at position j gives me p_i - (j - 1) shakes, and is eligible only if j <= b_u - b_i
# The series of k rousts will result in the loss of 0 + 1 + ... + (k - 1) shakes regardless of which competitor is rousted in which action
# Hence, ordering of the competitors is irrelevant to the total shakes obtained
# Select by p descending with a feasibility check, admit one if a free bucket <= b_u - b_i exists, take latest free bucket
# The k-th admission nets p - (k - 1), stop at the first non positive value
n,bu,pu = map(int,stdin.readline().split())
weak,strong = [],[]
for _ in range(n):
    b,p = map(int,stdin.readline().split())
    if b < bu:
        weak.append((b,p))
    else:
        strong.append((b,p))
W = len(weak)
buckets = UnionFind(W + 1)
low = list(range(W + 1))
weak.sort(key = lambda x: -x[1])
total = k = 0
for b,p in weak:
    if p - k <= 0:                    
        break
    d = min(bu - b, W)
    t = low[buckets.findSet(d)]
    if t == 0:
        continue                       # no free bucket <= d; they still get swept up later
    new_low = low[buckets.findSet(t - 1)]
    buckets.unionSet(t, t - 1)
    low[buckets.findSet(t)] = new_low
    total += p
    k += 1
C = pu + total - k * (k - 1) // 2
ans = len(weak)
for b,p in strong:
    if bu + C > b + p:
        ans += 1
print(ans)
