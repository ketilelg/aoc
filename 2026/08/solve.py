import sys
from math import sqrt

with open(sys.argv[1] if (len(sys.argv) == 2) else "input") as f:
    inp = f.read().strip().split("\n")

p1 = p2 = 0


seed = inp[0].split(": ")[1]
pwstart = int(inp[1].split(": ")[1])
pwlen = int(inp[2].split(": ")[1])


def findit(pwstart):
    ml = int(sqrt(pwstart) * 3)
    cs = 1
    ll = len(seed)
    pw = seed
    cs = 1
    while ll + cs < pwstart:
        if cs == 1:
            pw = pw + pw[0]
        elif len(pw) < ml:
            pw = pw + pw[(cs - 1) * 2 : cs - 2 : -1]

        ll += cs
        cs += 1
    pstart = (2 * (cs - 1)) - (pwstart - ll) - pwlen + 1
    pend = pstart + pwlen
#    print("pst", pstart, pend)
    return pw[pend:pstart:-1]


print("1:", findit(pwstart))
print("2:", findit(pwstart + 100000000000000))
