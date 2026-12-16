from sys import stdin,stdout

def get_power_of_two(n):
    if n > 0 and (n & (n - 1)) == 0:
        return n.bit_length() - 1
    return None

for _ in range(int(stdin.readline())):
    # points (x,y) of colour k satisfy the condition x + y = 2^k - 1
    x,y = map(int,stdin.readline().split())
    k = get_power_of_two(x + y + 1)
    stdout.write("-1\n") if k is None else stdout.write(f"{k}\n")
