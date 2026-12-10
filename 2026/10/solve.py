import sys
from collections import defaultdict
import re
from functools import cache

sys.setrecursionlimit(20000)


with open(sys.argv[1] if (len(sys.argv) == 2) else 'input') as f:
    inp = f.read().strip().split("\n\n")

p1=p2=0

dirs={"U":(-1,0),"R":(0,1),"D":(1,0),"L":(0,-1)}

def printm(m):
    print("map")
    for l in m:
        for c in l:
           print(c,end="")
        print("---")

def findpath(m,x,y,p,l):
    #find @, starting at x,y
#    printm(m)
    l+=1
    ll=100000
    for d in dirs:
#        print("dd",d,dirs[d])
        nx=x+dirs[d][1]
        ny=y+dirs[d][0]
        pp=p
        if m[ny][nx]=="S":
            print("ffound shelter",x,y,l,p)
            return l, p + d
        elif m[ny][nx]==".":
            m[ny][nx]=l
            p+=d
            llx,ppx=findpath(m,nx,ny,p+d,l)
            if llx<ll:
                ll=llx
                pp=ppx
    return ll,pp       

p1=1        
for l in inp:
    ss=0
    m=[]
    for ll in l.split("\n"):
        m.append(list(ll))
    print("\n region \n")
    y=1
    for x in range(len(m[y])):
        if m[y][x]=="@":
            print("Robot",x,y)
            l,p=findpath(m,x,y,"",0)
            ss+=l
            print("found shelter",l,p)
    p1*=ss
print("1:",p1)
print("2:",p2)
