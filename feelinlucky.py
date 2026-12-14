# check if it is possible to get a combination of 4 unique indices
# total possible outcomes = 4^4 = 256
def is_possible(pos):
    curr = [{p} for p in pos[0]]
    for i in range(1,len(pos)):
        new = []
        for prev in curr:
            for elem in pos[i]:
                temp_copy = {x for x in prev}
                temp_copy.add(elem)
                if len(temp_copy) == i + 1:
                    new.append(temp_copy)
        curr = new
    return 1 if any(len(s) == 4 for s in curr) else 0
        
reels = [input().strip() for _ in range(4)]
target = "ICPC"
pos = [[] for _ in range(4)]
for i in range(4):
    letters = set(reels[i])
    for j in range(4):
        if target[j] in letters:
            pos[j].append(i)
print(is_possible(pos))
