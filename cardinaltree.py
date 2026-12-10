from sys import stdin

def check_match(grid,sx,sy,pattern):
    for i in range(len(pattern)):
        for j in range(len(pattern[0])):
            if grid[sx + i][sy + j] != pattern[i][j]:
                return False
    return True

# runs in O(nm) time since size of pattern is fixed at 5 x 3
def find_pattern(grid,n,m,pattern):
    for i in range(n - len(pattern) + 1):
        for j in range(m - len(pattern[0]) + 1):
            if check_match(grid,i,j,pattern):
                return f"{i + 1} {j + 1}"
    return "-1"

pattern = [[4,2,6],
           [2,1,1],
           [5,2,6],
           [1,1,2],
           [5,2,3]
           ]
n,m = map(int,stdin.readline().split())
grid = [list(map(int,stdin.readline().split())) for _ in range(n)]
print(find_pattern(grid,n,m,pattern))
