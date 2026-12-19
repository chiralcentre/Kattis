from sys import stdin,stdout

# code runs in O(n log n), since now an O(1) jump is done per match, and every match consumes at least k games
INF = pow(10,18)
for _ in range(int(stdin.readline())):
    n = int(stdin.readline())
    results = stdin.readline().strip()
    pos_A,pos_B = [],[]
    for i in range(n):
        if results[i] == "A":
            pos_A.append(i)
        else:
            pos_B.append(i)
    # k = 1 is always possible
    answer = ["1"]
    for k in range(2,n + 1):
        # a,b represent number of A-wins,number of B wins so far
        # at start of every match at index i, a + b = i
        a,b,curr = 0,0,0
        while curr < n:
            b = curr - a
            first = pos_A[a + k - 1] if a + k - 1 < len(pos_A) else INF
            second = pos_B[b + k - 1] if b + k - 1 < len(pos_B) else INF
            if first < second:
                a += k
                curr = first + 1
            elif second < first:
                b += k
                curr = second + 1
                a = curr - b
            else: # both infinity
                break
        if curr == n:
            answer.append(str(k))
    stdout.write(f"{len(answer)}\n")
    stdout.write(" ".join(answer))
    stdout.write("\n")
