import sys
from collections import defaultdict
import re
from functools import cache


with open(sys.argv[1] if (len(sys.argv) == 2) else 'input') as f:
    inp = f.read().strip().split(" ")

p1=p2=0

vals=set()
vals.add(0)

def bpress(button,screen):
    if button == "[bksp]":
        r=screen//10
    elif button== "[oct]":
        r=int(oct(screen)[2:])
    elif "*" in button:
        r=int(button[2:-1])*screen
    elif "/" in button:
        r=screen//int(button[2:-1])
    elif "->" in button:
        fra=button[1]
        til=button[-2]
        r=int(str(screen).replace(fra,til))
    else:
        r=(screen*10)+int(button[1:-1])
    if r<10000:
        return r
    else:
        return screen    


def presses(n):
    global vals
    if n>0:
#        print("pp",n,len(vals))
        vv=set()
        for a in inp:
            for v in vals:
#                print("ppv",n,a,v)
                vv.add(bpress(a,v))
        vals=vals.union(vv)
        presses(n-1)

presses(3)
p1=sum(vals)
print("1:",p1)

on=0
nn=len(vals)
while nn!=on:
    presses(1)
    on=nn
    nn=len(vals)
#    print("sdf",nn,on,ii)
p2=sum(vals)
print("2:",p2)
