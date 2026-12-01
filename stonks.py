from sys import stdin

n = int(stdin.readline())
stock_prices = {}
for _ in range(n):
    s,p,t = stdin.readline().split()
    p,t = int(p),int(t)
    if s not in stock_prices:
        stock_prices[s] = [(p,t)]
    else:
        stock_prices[s].append((p,t))
# sort by time
for k in stock_prices:
    stock_prices[k].sort(key = lambda x: x[1])
ans = 0
for k,v in stock_prices.items():
    best,prev = 0,v[0][0]
    for i in range(1,len(v)):
        curr = v[i][0]
        if curr <= prev:
            prev = curr
        else:
            best = max(best, curr - prev)
    ans += best
print(ans)
