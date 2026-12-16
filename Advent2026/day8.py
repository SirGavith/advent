import math

alllines = []
with open("data/input.txt", "r", encoding="utf-8") as file:
    for line in file:
        alllines.append(line.strip().split(' '))

seed = alllines[0][1]
start  = int(alllines[1][2]) + 100000000000000
length = int(alllines[2][2])

print(seed, start, length)


# Returns the length of the password after step N
def get_step_totallength(N: int):
    return len(seed) + (N * (N + 1)) // 2

# Returns step given an index in the output
def get_step_number(index: int) -> int:
    return math.ceil(0.5 * (-1 + math.sqrt(1-4*2*(len(seed)-index))))

def find_char(index: int) -> str:
    #Base case
    if index <= len(seed):
        return seed[index - 1]

    N = get_step_number(index)

    # Index (1-indexed) in the Nth step copy
    stepOffset = index - get_step_totallength(N-1)
    copyPos = 2 * N - stepOffset

    return find_char(copyPos)

pwd = ''.join(find_char(start + i) for i in range(length))
print(pwd)