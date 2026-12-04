import math
import sys

with open(sys.argv[1] if (len(sys.argv) == 2) else "input") as f:
    inp = f.read().strip().split("\n")

p1 = p2 = 0

for l in inp:
    print("l", l.count("?"), l)


def instcheck(inst, barcode):
    # retur TRUE om inst kan generere barcode
    lb = len(barcode)
    li = len(inst)
    f = math.ceil(lb / li)
    #    tstr = inst * f
    print("ic", inst, barcode)
    for p, c in enumerate(barcode):
        if c != "?" and c != inst[p % li]:
            return False
    print("ichit", inst)
    return True


atoms = "roygbv"


def geninst(inst, bc, rd):
    print("geninst", inst, bc, rd)
    if rd < 0:
        return -1, "none"
    if inst[-1:] == "?":
        #        print("?", inst)
        xi = inst[:-1]
        bil = 100  # beste instruksjonslengde
        for c in atoms:
            inst = xi + c
            if instcheck(inst, bc):
                print("gif1", inst)
                return len(inst), inst
        for c in atoms:
            inst = xi + c
            #            print("fc", inst, rd)
            bb, ii = geninst(inst, bc, rd - 1)
            bil = min(bil, bb)
        if bil > 0:
            print("gif3", bil, ii)
            return bil, ii
    if instcheck(inst, bc):
        print("gif2", inst, bc, len(inst))
        return len(inst), inst

    return geninst(inst + bc[len(inst)], bc, rd - 1)


def findinst(bc):
    for l in range(1, len(bc) + 1):
        ll, ii = geninst(bc[0], bc, l)
        if ll > 0:
            print("Found", ii, ll)
            return ll
    return len(bc)


for l in inp:
    print("--l", l)
    ll = findinst(l)
    print("fll", l, ll)
    p1 += ll
#    p1 += geninst(l[0], l, 0)

linp = "".join(inp)
# p2 = findinst(linp)
print("1:", p1)
print("2:", p2)
