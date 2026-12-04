import sys

with open(sys.argv[1] if (len(sys.argv) == 2) else "input") as f:
    inp = f.read().strip().split("\n")

p1 = p2 = 0

#for l in inp:
#    print("l", l)

w = len(inp[0])
h = len(inp)
trees = set()
for y in range(h):
    for x in range(w):
        if inp[y][x] == "#":
            #            print("tree",x,y)
            trees.add((x, y))
            # se etter kvadrat mot h/ned
            for d in range(1, min(h - y, w - x)):
                if (
                    inp[y + d][x] == "#"
                    and inp[y + d][x + d] == "#"
                    and inp[y][x + d] == "#"
                ):
                    p1 += 1
for y in range(h):
    for x in range(w):
        if inp[y][x] == "#":
            for d in range(1, h - y):  # d= manhattan dist
                for r in range(d):  # brekking av d
                    if (
                        (x + d - r, y + r) in trees
                        and (x + d - r - r, y + d) in trees
                        and (x - r, y + d - r) in trees
                    ):
                        p2 += 1
                        

print("1:", p1)
print("2:", p2)
