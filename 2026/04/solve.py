import math
import sys

with open(sys.argv[1] if (len(sys.argv) == 2) else "input") as f:
    inp = f.read().strip().split("\n")

p1 = p2 = 0

def instlen(l):
    il=len(l)
    for ll in range(1,len(l)+1):
        ok=True
        for slice in range(ll):
            ss=l[slice::ll]
            ss=ss.replace("?","")
            if len(set(ss))>1:
                ok=False
                break
        if ok:
            return ll
    

for l in inp:
    p1+=instlen(l)

p2 = instlen("".join(inp))

print("1:", p1)
print("2:", p2)
