import numpy as np
import numpy.typing as npt

alllines: list[list[str]] = []
with open("data/input.txt", "r", encoding="utf-8") as file:
    for line in file:
        alllines.append(list(line.strip()))


def printmap(map: npt.Array2D[np.str_]):
    for line in map.tolist():
        print(''.join(line[0:map.shape[0]]))
    print()
    

def getneighbors(map: npt.Array2D[np.str_], r: int, c: int):
    up = map[r-1,c] if r != 0 else None
    down = map[r+1,c] if r+1 != map.shape[0] else None
    left = map[r,c-1] if c != 0 else None
    right = map[r,c+1] if c+1 != map.shape[1] else None
    return up, down, left, right

def getWantsNwants(map: npt.Array2D[np.str_], r: int, c: int):
    up, down, left, right = getneighbors(map, r, c)

    uwant = up == '7' or up == 'F' or up == '|'
    dwant = down == 'L' or down == 'J' or down == '|'
    lwant = left == 'L' or left == 'F' or left == '-'
    rwant = right == 'J' or right == '7' or right == '-'

    unwant = (not uwant and up != '.') or up == None
    dnwant = (not dwant and down != '.') or down == None
    lnwant = (not lwant and left != '.') or left == None
    rnwant = (not rwant and right != '.') or right == None

    return (uwant, dwant, lwant, rwant), (unwant, dnwant, lnwant, rnwant)

def hasLoopAt(map: npt.Array2D[np.str_], r: int, c: int):
    if not '.' in map:
        return None

    wire = set([(r,c)])
    rr, cc = r, c
    trace = str(map[rr,cc])
    
    while True:       
        cons: tuple[tuple[int,int], tuple[int,int]] = ((0,0),(0,0))
        if trace == '-':
            cons = ((rr,cc-1),(rr,cc+1))
        elif trace == '|':
            cons = ((rr-1,cc),(rr+1,cc))
        elif trace == '7':
            cons = ((rr,cc-1),(rr+1,cc))
        elif trace == 'J':
            cons = ((rr,cc-1),(rr-1,cc))
        elif trace == 'F':
            cons = ((rr,cc+1),(rr+1,cc))
        elif trace == 'L':
            cons = ((rr-1,cc),(rr,cc+1)) 
        else: assert False

        for con in cons:
            if map[*con] == '.': return False # wire is not a loop
            if map[*con] == '#': assert False # ran into wall

        if cons[0] in wire and cons[1] in wire:
            return True

        if cons[0] in wire:
            rr, cc = cons[1]
        else:
            rr, cc = cons[0]
        trace = str(map[rr,cc])

        wire.add(cons[0])
        wire.add(cons[1])


def makesimplemoves(map: npt.Array2D[np.str_]):
    while True:
        madeChange = False
        for r in range(0, map.shape[0]):
            for c in range(0, map.shape[1]):
                trace = map[r,c]

                if trace != '.': continue

                #try to fill in damaged trace

                wants, notwants = getWantsNwants(map, r, c)

                wantsC = wants.count(True)
                if wantsC == 2:
                    uwant, dwant, lwant, rwant = wants
                    if uwant and dwant:
                        map[r,c] = '|'
                    elif uwant and lwant:
                        map[r,c] = 'J'
                    elif uwant and rwant:
                        map[r,c] = 'L'
                    elif lwant and rwant:
                        map[r,c] = '-'
                    elif lwant and dwant:
                        map[r,c] = '7'
                    elif dwant and rwant:
                        map[r,c] = 'F'
                    else: assert False
                    madeChange = True

                    loop = hasLoopAt(map, r, c)
                    if loop is None:
                        return None
                    elif loop is True:
                        return False
                elif wantsC >= 3:
                    return False

                notwantsC = notwants.count(True)
                if notwantsC == 2:
                    unwant, dnwant, lnwant, rnwant = notwants
                    if unwant and dnwant:
                        map[r,c] = '-'
                    elif unwant and lnwant:
                        map[r,c] = 'F'
                    elif unwant and rnwant:
                        map[r,c] = '7'
                    elif lnwant and rnwant:
                        map[r,c] = '|'
                    elif lnwant and dnwant:
                        map[r,c] = 'L'
                    elif dnwant and rnwant:
                        map[r,c] = 'J'
                    else: assert False
                    madeChange = True

                    loop = hasLoopAt(map, r, c)
                    if loop is None:
                        return None
                    elif loop is True:
                        return False
                    
                elif notwantsC >= 3:
                    return False

        if not madeChange:
            return True

def calcPrintTime(map: npt.Array2D[np.str_]):
    printTime = np.zeros_like(map, dtype=np.int64)

    printTimeMap = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }

    for r in range(0, map.shape[0]):
        for c in range(0, map.shape[1]):
            trace = map[r,c]
            if trace in printTimeMap:
                factor = 1 + r + 1000 * c
                printTime[r,c] = printTimeMap[trace] * factor

    return sum(printTime.flat)

def branchPossibilities(map: npt.Array2D[np.str_]):
    valid = makesimplemoves(map)
    if valid is False:
        return False, None
    if valid is None:
        return True, map
    
    # printmap(map)

    while '.' in map:
        dots = np.argwhere(map == '.')
        r,c = (int(i) for i in dots[0])

        wants, notwants = getWantsNwants(map, r, c)
        wantsC = wants.count(True)
        notwantsC = notwants.count(True)
        if wantsC >= 2:
            assert False
        if notwantsC >= 2:
            assert False

        #wantsC and notwantsC are both either 0 or 1
        if wantsC == 1 and notwantsC == 1:
            uwant, dwant, lwant, rwant = wants
            unwant, dnwant, lnwant, rnwant = notwants

            possibilities: list[str] = []

            if uwant and dnwant:
                possibilities = ['L', 'J']                
            elif uwant and lnwant:
                possibilities = ['L', '|']
            elif uwant and rnwant:
                possibilities = ['L', 'J']

            elif dwant and unwant:
                possibilities = ['7', 'F']                
            elif dwant and lnwant:
                possibilities = ['F', '|']
            elif dwant and rnwant:
                possibilities = ['7', '|']

            elif lwant and unwant:
                possibilities = ['7', '-']                
            elif lwant and dnwant:
                possibilities = ['J', '-']
            elif lwant and rnwant:
                possibilities = ['7', 'J']

            elif rwant and unwant:
                possibilities = ['-', 'F']                
            elif rwant and dnwant:
                possibilities = ['-', 'L']
            elif rwant and lnwant:
                possibilities = ['L', 'F']

            existsPossibility = False

            for p in possibilities:
                m = map.copy()
                m[r,c] = p

                loop = hasLoopAt(m, r, c)
                if loop is None:
                    return True, m
                elif loop is True:
                    continue
                     
                print(f'trying {p} at {r},{c}')
                valid, nm = branchPossibilities(m)
                if valid:
                    print(f'worked: {p} at {r},{c}')
                    existsPossibility = True
                    assert nm is not None
                    return True, nm
                else:
                    print(f'failed: {p} at {r},{c}')

            if not existsPossibility:
                return False, None

        else: continue # try to find another dot instead

    return True, map


m: npt.Array2D[np.str_] = np.array(alllines, dtype=np.str_)
makesimplemoves(m)
printmap(m)
v, mm = branchPossibilities(m)
if not v or mm is None: assert False
m = mm
printmap(m)

print(calcPrintTime(m))

# print(len(m.flat))
# print(list(m.flat).count('.'))
# print(list(m.flat).count('.') / len(m.flat))
