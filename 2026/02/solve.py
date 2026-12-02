import sys

with open(sys.argv[1] if (len(sys.argv) == 2) else "input") as f:
    inp = f.read().strip()

p1 = p2 = 0

rmap = "roygbv"

p2 = p1 = pos = rmap.index("r")
for c in inp:
    print("cc", c)
    np = rmap.index(c)
    if np <= pos:
        p1 += len(rmap)
    p1 += np - pos
    pos = np

p2map = "rvbgyo"
pos = 0
for c in p2map:
    nc = inp.count(c)
    if nc > 0:
        print("p2p2", c, nc)
        np = rmap.index(c)
        d = np - pos
        if np <= pos:
            d += len(rmap)
        p2 += d + (len(rmap) * (nc - 1))
        pos = np
        print("p2..", p2, pos, d)

print("1:", p1)
print("2:", p2)
