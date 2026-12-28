from sys import stdin,stdout

movements = [(-1,0,"D"),(0,1,"L"),(1,0,"U"),(0,-1,"R")]
def possiblepositions(i,j,r,c):
    return [(i+x,j+y,d) for x,y,d in movements if i + x in range(r) and j + y in range(c)]

# code runs in O(n^2) per test case
# propagate outwards from boundary vertices, reverse directions of edges
def solve(n,grid):
    frontier = []
    output = [["" for i in range(n)] for j in range(n)]
    # populate initial frontier from boundary vertices
    # boundary vertices (x,y) either have x = 0 or x = n - 1 or y = 0 or y = n - 1
    # non-corner boundaries
    for i in range(1,n - 1):
        for r,c,d in [(0,i,"U"),(n - 1,i,"D"),(i,0,"L"),(i,n - 1,"R")]:
            if grid[r][c] in (d,"?"):
                frontier.append((r,c))
                output[r][c] = d
    # handle four corner cells
    corners = [(0,0,"U","L"),(0,n - 1,"U","R"),(n - 1,0,"D","L"),(n - 1,n - 1,"D","R")]
    for r,c,d1,d2 in corners:
        if grid[r][c] == "?":
            output[r][c] = d1
            frontier.append((r,c))
        elif grid[r][c] in (d1,d2):
            output[r][c] = grid[r][c]
            frontier.append((r,c))
    seen = len(frontier)
    while frontier:
        a,b = frontier.pop()
        for x,y,d in possiblepositions(a,b,n,n):
            if output[x][y] == "" and grid[x][y] in (d,"?"):
                output[x][y] = d
                frontier.append((x,y))
                seen += 1
    return "\n".join("".join(row) for row in output) if seen == n * n else "-1"
                
    
for _ in range(int(stdin.readline())):
    n = int(stdin.readline())
    grid = [stdin.readline().strip() for _ in range(n)]
    stdout.write(solve(n,grid))
    stdout.write("\n")
