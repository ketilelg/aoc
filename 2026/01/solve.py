import math
import sys

with open(sys.argv[1] if (len(sys.argv) == 2) else "input") as f:
    inp = list(map(int, f.read().strip().split("\n")))

p1 = p2 = 0

nn = {}
for n in inp:
    if n in nn:
        nn[n] += 1
    else:
        nn[n] = 1

nns = list(dict(sorted(nn.items(), key=lambda i: i[1])).keys())
p1 = math.prod(nns[-3:])
p2 = math.prod(nns[:3])
print("1:", p1)
print("2:", p2)
