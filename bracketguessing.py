from sys import stdin

n = int(stdin.readline())
# top of stack represents index that may be part of a RDS, and has not been explored yet
# the number of iterations in the for loop is n, and so number of queries < n
# when a 1 is taken in, the RDS runs from (new top of stack) + 1 to the current index, where an empty stack counts as top = 0.
stack,B,best = [],0,None
for i in range(1,n + 1):
    if not stack:
        stack.append(i)
    else:
        u = stack[-1]
        print(f"? {u} {i}",flush = True)
        res = int(stdin.readline())
        if res:
            stack.pop()
            t = 0 if not stack else stack[-1]
            L = i - t
            if L > B:
                B = L
                best = (t + 1,i) 
        else:
            stack.append(i)
print("! none") if best is None else print(f"! {best[0]} {best[1]}") 
