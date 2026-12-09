from sys import stdin,stdout

s1,s2 = stdin.readline().strip(),stdin.readline().strip()
f1,f2 = {},{}
for c in s1:
    f1[c] = f1.get(c,0) + 1
for c in s2:
    f2[c] = f2.get(c,0) + 1
stdout.write(s1)
for k,v in f2.items():
    for _ in range(max(0,v - f1.get(k,0))):
        stdout.write(k)
