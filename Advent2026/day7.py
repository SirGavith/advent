

alllines = []
with open("data/input.txt", "r", encoding="utf-8") as file:
    for line in file:
        alllines.append(line.strip().split(' '))


locations: dict[str, tuple[int,int]] = {}

lines = []

for line in alllines:
    if line[2] == 'at':
        coords = line[3].split(',')
        locations[line[0]] = (int(coords[0]), int(coords[1]))
    else:
        lines.append(line)

target = 'X'


def solvesimply():
    global lines
    while target not in locations:
        newlines = []
        for line in lines:
            x,y,z = line[0], line[3], line[-1]

            if len(line) == 5 and line[4] in locations: # relative
                coordst = line[2].split(',')
                fromloc = locations[line[4]]
                coords = (fromloc[0] + int(coordst[0]), fromloc[1] + int(coordst[1]))

                if line[0] in locations: assert locations[line[0]] == coords
                locations[line[0]] = coords

            elif len(line) == 5 and line[0] in locations: # relative, backwards
                    coordst = line[2].split(',')
                    fromloc = locations[line[0]]
                    coords = (fromloc[0] - int(coordst[0]), fromloc[1] - int(coordst[1]))

                    if line[4] in locations: assert locations[line[4]] == coords
                    locations[line[4]] = coords
            
            elif len(line) == 6 and y in locations and z in locations:
                # x must be between y and z  
                yloc, zloc = locations[y], locations[z]

                xloc = ((yloc[0] + zloc[0]) // 2, (yloc[1] + zloc[1]) // 2)
                locations[x] = xloc

            elif len(line) == 6 and x in locations and y in locations:
                #z must be over the difference
                xloc, yloc = locations[x], locations[y]

                zloc = (2 * xloc[0] - yloc[0], 2 * xloc[1] - yloc[1])
                locations[z] = zloc

            elif len(line) == 6 and x in locations and z in locations:
                #y must be over the difference
                xloc, zloc = locations[x], locations[z]
                
                yloc = (2 * xloc[0] - zloc[0], 2 * xloc[1] - zloc[1])
                locations[y] = yloc

            
            else:
                newlines.append(line)


        if len(newlines) == len(lines): return
        lines = newlines
        print(len(newlines))


solvesimply()

betweens = [l for l in lines if len(l) == 6]


for line in betweens:
    x,y,z = line[0], line[3], line[-1]

    for line2 in betweens:
        i,j,k = line2[0], line2[3], line2[-1]
        if x == i and y == j and z == k: continue

        a,b,c,d = None, None, None, None

        if x == j and z == i and y in locations and k in locations:
            #x = j and z = i
            a = y
            b = x
            c = z
            d = k

        elif x == k and z == i and y in locations and j in locations:
            #x = k and z = i
            a = y
            b = x
            c = z
            d = j

        elif x == j and y == i and z in locations and k in locations:
            #x = j and y = i
            a = z
            b = x
            c = y
            d = k

        elif x == k and y == i and z in locations and j in locations:
            #x = k and y = i
            a = z
            b = x
            c = y
            d = j

        if a is None or b is None or c is None or d is None: continue


        aloc = locations[a]
        dloc = locations[d]

        delta = ((dloc[0] - aloc[0]) // 3, (dloc[1] - aloc[1]) // 3)

        cloc = (dloc[0] + delta[0], dloc[1] + delta[1])
        bloc = (aloc[0] - delta[0], aloc[1] - delta[1])

        locations[c] = cloc
        locations[d] = dloc

        print('double trouble resovled')




if target in locations:
    print(target, locations[target])