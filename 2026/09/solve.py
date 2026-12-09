import sys
from collections import defaultdict
import re
from functools import cache


with open(sys.argv[1] if (len(sys.argv) == 2) else 'input') as f:
    inp = f.read().strip().split("\n")

p1=p2=0

w=len(inp[0])
h=len(inp)

pcb=[[" "]*(w+2)]

for l in inp:
    pcb.append([" "]+list(l)+[" "])
pcb.append([" "]*(w+2))

Changed=True
while Changed:
    print("round")
    Changed=False
    for y in range(1,h+1):
        for x in range(1,w+1):
            print(pcb[y][x],end="")
            if pcb[y][x]==".":
                if pcb[y][x-1] in r"FL-" and pcb[y][x+1] in r"7J-":
                    pcb[y][x]="-"
                    Changed=True
                elif pcb[y-1][x] in r"F7|" and pcb[y+1][x] in r"JL|":
                    pcb[y][x]="|"
                    Changed=True
                elif pcb[y-1][x] in r" #LJ" and pcb[y][x-1] in r" #J7":
                    pcb[y][x]="F"
                    Changed=True
                elif pcb[y-1][x] in r" #LJ" and pcb[y][x+1] in r" #FL":
                    pcb[y][x]="7"
                    Changed=True
                elif pcb[y+1][x] in r" #7F" and pcb[y][x-1] in r" #F7":
                    pcb[y][x]="L"
                    Changed=True
                elif pcb[y+1][x] in r" #7F" and pcb[y][x+1] in r" #FL":
                    pcb[y][x]="J"
                    Changed=True

        print("X")

print("1:",p1)
print("2:",p2)
