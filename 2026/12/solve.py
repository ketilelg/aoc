import sys

with open(sys.argv[1] if (len(sys.argv) == 2) else "input") as f:
    inp = f.read().strip().split("\n\n\n")

p1 = p2 = 0

rooms = {}
for l in inp:
    #    print("l", l)
    parts = l.split("\n\n")
    name = parts[0].split('"')[1]
    print("name", name)
    rooms[name] = {
        "rec": parts[1].split("\n"),
        "walls": list(map(list, parts[2].split("\n"))),
    }


def mazerun(maze, sx, sy, tx, ty):
    cost = 0
    sol = []
    tests = [(sx, sy, 0)]
    seen = [(sx, sy)]
    while tests:
        x, y, cost = tests.pop(0)
        maze[y][x] = str(cost)
        if x == tx and y == ty:
            sol.append((x, y))
            break
        sol.append((x, y, cost))
        cost += 1
        for dxy in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
            nx = x + dxy[0]
            ny = y + dxy[1]
            if (
                (nx >= 0)
                and (nx < len(maze))
                and (ny >= 0)
                and (ny < len(maze))
                and maze[ny][nx] != "#"
                and (nx, ny) not in seen
            ):
                tests.append((nx, ny, cost))
                seen.append((nx, ny))

    return sol, cost


endp = len(rooms["T"]["walls"]) - 1
midp = endp // 2
for r in rooms:
    print("rr", r)
    #    print("rec: ", rooms[r]["rec"])
    nsol = 0
    for pp in [
        (0, midp, midp, 0),
        (0, midp, endp, midp),
        (0, midp, midp, endp),
        (midp, 0, endp, midp),
        (midp, 0, midp, endp),
        (endp, midp, midp, endp),
    ]:
        mr = mazerun(rooms[r]["walls"], pp[0], pp[1], pp[2], pp[3])
        sss = (pp[2], pp[3]) in mr[0]
        if sss:
            nsol += 1
    print("nsol", nsol)
#        print("sss", pp, sss, mr[1])
#    for rr in rooms[r]["walls"]:
#        print("w: ", rr)


# def finddir(level,room,sx,sy,tx,ty):
#     #returns shortest paths, with length, from w to e, w to n, w to s, n to s, n to e, e to s
#     if level==0: #bottom, we look at phys map
#         # do maze-run from w, n, e,
#         # return the (up to) 6 possible pathlengths
#     else: # recursive
#         # mazerun, but based on distanceweights, each


print("1:", p1)
print("2:", p2)
