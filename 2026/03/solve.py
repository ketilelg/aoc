import sys
from collections import defaultdict
import re
from functools import cache


with open(sys.argv[1] if (len(sys.argv) == 2) else 'input') as f:
    inp = f.read().strip().split("\n")

p1=p2=0

for l in inp:
    print("l",l)

w=len(inp[0])
h=len(inp)
trees=[]
for y in range(0,h):
    for x in range(0,w):
        if inp[y][x]=="#":
#            print("tree",x,y)
            trees.append((x,y))
            # se etter kvadrat mot h/ned
            for d in range(1,min(h-y,w-x)):
                if inp[y+d][x]=="#" and inp[y+d][x+d]=="#" and inp[y][x+d]=="#":
                    p1+=1
                    print("square",x,y,d)
                #roter..?
            for d in range(1,max(h-y,w-x)):
                for r in range(0,d+1):
                    print("p2s",r,d,x,y)
                    if x>=r and y+d<h and x+d-r<w and inp[y+r][x+d-r]=="#" and \
                        inp[y+d][x+d-r]=="#" and inp[y+d-r][x-r]=="#":
                        p2+=1
                        print("square2",x,y,r,d)
                                        
                


#print("tt",trees)

# for t in trees:

print("1:",p1)
print("2:",p2)
