from sys import stdin

r,c = map(int,stdin.readline().split())
grid = [stdin.readline().strip() for _ in range(r)]
# for every cell (i + 1,j), there are 2 possible parents: (i + 1,j), (i,j + 1)
# cell (i + 1,j) cannot be a parent if grid[i + 1][j] != "*" or a placement sits above (i,j) in column j
# cell (i,j + 1) cannot be a parent if grid[i][j + 1] != "*" or a placement sits to the left of (i,j) in row i
placements = 0
column_seen = [False for _ in range(c)]
for i in range(r):
    row_seen = False
    for j in range(c):
        if grid[i][j] == "*":
            is_first_possible = i + 1 in range(r) and grid[i + 1][j] == "*" and not column_seen[j]
            is_second_possible = j + 1 in range(c) and grid[i][j + 1] == "*" and not row_seen
            if not is_first_possible and not is_second_possible:
                placements += 1
                row_seen = True
                column_seen[j] = True
print(placements)                
