import sys
from collections import defaultdict
import re
from functools import cache
import math


with open(sys.argv[1] if (len(sys.argv) == 2) else 'input') as f:
    inp = f.read().strip().split("\n")

p1=p2=0

for l in inp:
    print("l",l.count("?"),l)

def instcheck(inst,barcode):
    #retur TRUE om inst kan generere barcode
    lb=len(barcode)
    li=len(inst)
    f=math.ceil(lb/li)
    tstr=inst*f
    print("ic",inst,barcode,tstr)
    res=True
    for p,c in enumerate(barcode):
        if c!="?" and c!=tstr[p]:
            res=False
    return res

atoms="roygbv"

def geninst(inst,bc,rd):
    print("geninst",inst,bc,rd)
    if inst[-1:]=="?":
        print("?",inst)
        xi=inst[:-1]
        for c in atoms:
            inst=xi+c
            return geninst(inst,bc,rd+1)     
    if instcheck(inst,bc):
        return(len(inst))

    return(geninst(inst+bc[len(inst)],bc,rd+1))        

for l in inp:
    p1+=geninst(l[0],l,0)


print("1:",p1)
print("2:",p2)
