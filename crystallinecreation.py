from sys import stdin

movements = [(-1,0),(0,-1)]
def possiblepositions(i,j,r,c,grid):
    return [(i+x,j+y) for x,y in movements if i + x in range(r) and j + y in range(c) and grid[i+x][j+y] != "."]

# perform DFS from rightmost and lowest cell, only move left and up
# code runs in O(r + c) time
r,c = map(int,stdin.readline().split())
grid = [stdin.readline().strip() for _ in range(r)]
visited = [[False for j in range(c)] for i in range(r)]
ans = 0
for i in range(r - 1,-1,-1):
    for j in range(c - 1,-1,-1):
        if grid[i][j] == "*" and not visited[i][j]:
            ans += 1
            visited[i][j] = True
            frontier = [(i,j)]
            while frontier:
                a,b = frontier.pop()
                for x,y in possiblepositions(a,b,r,c,grid):
                    if not visited[x][y]:
                        visited[x][y] = True
                        frontier.append((x,y))
print(ans)
