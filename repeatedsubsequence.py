from sys import stdin,stdout

# find a pair of duplicate letters with the smallest distance between them
def solve(n,s):
    indices = [[] for _ in range(26)]
    for i in range(n):
        idx = ord(s[i]) - ord('a')
        indices[idx].append(i)
    smallest,interval = pow(10,9),None
    for lst in indices:
        if len(lst) >= 2:
            for i in range(1,len(lst)):
                diff = lst[i] - lst[i - 1]
                if diff < smallest:
                    interval = (lst[i - 1],lst[i])
                    smallest = diff
    return "-1" if interval is None else s[:interval[0]] + s[interval[1]:]
    
for _ in range(int(stdin.readline())):
    n = int(stdin.readline())
    s = stdin.readline().strip()
    stdout.write(solve(n,s))
    stdout.write("\n")
