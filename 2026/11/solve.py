import sys
from collections import defaultdict
import re
from functools import cache


with open(sys.argv[1] if (len(sys.argv) == 2) else 'input') as f:
    inp = f.read().strip().split("\n")

p1=p2=0


def run(acc):
    for l in inp:
#        print("l",l,"acc",acc)
        inst=l.split(" ")
        if len(inst) < 6 or eval(" ".join(inst[6:])):
            ii=" ".join(inst[2:5])
            r=eval(ii)
            acc=r
#            print(" ii",acc,r,inst)
    return acc


print("1:",run(2026))

for aa in range(0,1000):
    if run(aa)==2026:
        p2+=1
        print("aa",aa)

print("2:",p2)
