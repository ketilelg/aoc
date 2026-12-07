import sys
from collections import defaultdict
import re
from functools import cache


with open(sys.argv[1] if (len(sys.argv) == 2) else 'input') as f:
    inp = f.read().strip().split("\n")

p1=p2=0

instr=dict()
betweensl=defaultdict(list)
betweensr=defaultdict(list)
froms=defaultdict(list)

for l in inp:
#    print("l",l)
    n,p=l.split(" is ")
    instr[n]=p
    ii=p.split(" ")
    if ii[0]=="between":
        betweensl[ii[1]].append((n,ii[3]))
        betweensr[ii[3]].append((ii[1],n))
    elif ii[1] == "from":
        froms[ii[2]].append((n,ii[0]))

# print("ii",instr)

#print("fff",froms)
#print("bbb",betweensl)
#print("bbr",betweensr)

def findloc(n):
    if n in instr:
        ii=instr[n].split(" ")
#        print("fl",n,ii)
        if ii[0]=="at":
            x,y=ii[1].split(",")
            return int(x),int(y)
        elif ii[0]=="between":
            if ii[1] in instr:
                x1,y1=map(int,findloc(ii[1]))
            if ii[3] in instr:
                x2,y2=map(int,findloc(ii[3]))
            return (x1+x2)/2,(y1+y2)/2
        else:
            rx,ry=map(int,ii[0].split(","))
            x,y=findloc(ii[2])
            return rx+x,ry+y
            
p1x,p1y=findloc("SHOVEL")

print("1:",p1x,p1y)


ni=inp

Changed=True
while Changed:
    Changed=False
    for i,l in enumerate(inp):
        print("l",i,l)
        n,p=l.split(" is ")
        instr[n]=p
        ii=p.split(" ")
        if ii[0]=="at":
            for ll in inp:
                ll=re.sub(r"\b"+n+r"\b",ii[1],ll)
                print("ll",ll)
        ni[i]=ll
print("inp",ni)


print("2:",p2)
