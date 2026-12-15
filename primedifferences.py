from sys import stdin,stdout

def solve(n):
    if n == 1:
        return "1"
    if n < 4:
        return "-1"
    # construct sequence in blocks of 4 where smallest number is a: {a + 2, a, a + 3, a + 1}
    # the next block will be {a + 6, a + 4, a + 7, a + 5}, and there is a difference of 5 between a + 1 and a + 6, which is prime
    # if n % 4 = 1, just append n (first element has gap of 3 from previous element)
    # if n % 4 = 2, end with a 6-block a, a+2, a+4, a+1, a+3, a+5 (first element has gap of 3 from previous element)
    # if n % 4 = 3, end with a 7-block a, a+2, a+5, a+3, a+1, a+4, a+6 (first element has gap of 3 from previous element)
    output = []
    a,L = 1,n
    while L > 7:
        output.extend([str(a + 2),str(a),str(a + 3),str(a + 1)])
        a += 4
        L -= 4
    if L == 4:
        output.extend([str(a + 2),str(a),str(a + 3),str(a + 1)])
    elif L == 5:
        output.extend([str(a + 2),str(a),str(a + 3),str(a + 1),str(n)])
    elif L == 6:
        output.extend([str(a),str(a + 2),str(a + 4),str(a + 1),str(a + 3),str(a + 5)])
    else: # L == 7
        output.extend([str(a),str(a + 2),str(a + 5),str(a + 3),str(a + 1),str(a + 4),str(a + 6)])
    return " ".join(output)
        
for _ in range(int(stdin.readline())):
    stdout.write(f"{solve(int(stdin.readline()))}\n")
