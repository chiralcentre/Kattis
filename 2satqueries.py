from sys import stdin
from random import shuffle

multipliers = {(1,1): ("F","F"),
               (-1,1): ("T","F"),
               (1,-1): ("F","T"),
               (-1,-1): ("T","T")}

# given any 2 variables, a maximum of 3 queries is needed to determine the exact value of each variable
# once a variable x has been found to be False, we can use the x OR y query for all other variables
# once a variable x has been found to be True, we can use the !x OR y query for all other variables
# given n variables (n > 2), maximum number of queries required to find assignments for all variables is n + 1
# in worst case where there are 1000 games and every game has only 10 variables, a maximum of 11000 queries are needed
# to pass the query limit, randomisation is needed
# in the 4 cases for first 2 variables, the number of queries required in each case is 1,2,3,3, with expected number of queries = 2.25
# expected number of queries for n variables (n > 2) = 2.25 + (n - 2) = n + 0.25
# with randomisation, expected queries for the worst case is 1000 * (10.25) = 10250 < 10400
def play_game():
    n = int(stdin.readline())
    assignments = [None for _ in range(n)]
    # find assignments for first two variables
    keys = list(multipliers.keys())
    shuffle(keys)
    for i in range(len(keys) - 1):
        m1,m2 = keys[i]
        print(f"{1 * m1} {2 * m2}",flush = True)
        res = stdin.readline().strip()
        if res == "F":
            a,b = multipliers[keys[i]]
            assignments[0],assignments[1] = a,b
            break
    else:
        a,b = multipliers[keys[-1]]
        assignments[0],assignments[1] = a,b
    # take first variable and use it to compare with other variables
    # negate it if necessary to make it False
    m = 1 if assignments[0] == "F" else -1
    for i in range(2,n):
        print(f"{1 * m} {i + 1}",flush = True)
        assignments[i] = stdin.readline().strip()
    print("".join(assignments),flush = True)
    
for _ in range(int(stdin.readline())):
    play_game()
