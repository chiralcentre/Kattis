mappings = {
    "A": "P", "P": "A",
    "B": "O", "O": "B",
    "C": "N", "N": "C",
    "D": "M", "M": "D",
    "E": "L", "L": "E",
    "F": "K", "K": "F",
    "G": "J", "J": "G",
    "H": "I", "I": "H"
    }

# copy every move that the opponent makes symmetrically
taken = 0
while taken < 16:
    move = input().split()
    output = [mappings[cell] for cell in move]
    print(" ".join(output),flush = True)
    taken += 2 * len(move)
