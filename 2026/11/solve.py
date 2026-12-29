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


def nur(vv): #run in reverse, build up list of possible inputs that vil give vv as result.
    slist=set() # liste av intervaller 
    slist.add((vv,vv))
    for l in reversed(inp):
        nslist=set()
        print("n",l,len(slist))
        inst=l.split(" ")
        for ts,te in slist: #ts=targetstart, te=targetend
            if len(inst) < 6: #enkel justering
                if inst[3] == "+":
                    nslist.add((ts - int(inst[4]),(te - int(inst[4])))
                elif inst[3] == "-":
                    nslist.add((int(inst[2])-ts,int(inst[2])-te))
                else:
                    print("hæ?")
                    exit()
            else: # en if, her kan det skje ting
                op = inst[7]
                comp = int(inst[8])
                if op == "<": # tenkt >=
                    if target >= comp: #ts eller te?  hvordan håndtere intervall..
                        nslist.add(target)
                    if inst[3] == "+":
                        ttt=target - int(inst[4])
                    elif inst[3] == "-":
                        ttt=int(inst[2])-target
                    else:
                        print("hæ2?")
                        exit()
#                    print("lt",ttt,comp)
                    if ttt < comp:
                        nslist.add(ttt)
                elif op == ">": # tenkt <=
                    if target <= comp:
                        nslist.add(target)
                    if inst[3] == "+":
                        ttt=target - int(inst[4])
                    elif inst[3] == "-":
                        ttt=int(inst[2])-target
                    else:
                        print("hæ2?")
                        exit()
#                    print("lt",ttt,comp)
                    if ttt > comp:
                        nslist.add(ttt)
                        
        #her må vi kompaktere lista, finne overlappende intervaller og kollapse dem
        slist=nslist.copy()   
#        print("loopend",slist,nslist)
    print("nur",slist)
    return(len(slist)) #nope. her må det summeres lengder av intervaller.
print("1:",run(2026))

p2=nur(2026)

print("2:",p2)
# 20 000 000 er for lite. 