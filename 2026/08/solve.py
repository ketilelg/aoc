import sys
from collections import defaultdict
import re
from functools import cache


with open(sys.argv[1] if (len(sys.argv) == 2) else 'input') as f:
    inp = f.read().strip().split("\n")

p1=p2=0


seed=inp[0].split(": ")[1]
pwstart=int(inp[1].split(": ")[1])
pwlen=int(inp[2].split(": ")[1])

pw=seed
cs=1

while len(pw) < pwstart+pwlen:
#    cs+=cl
    if cs==1:
        pw=pw+pw[0]
    else:
        pw=pw+pw[(cs-1)*2:cs-2:-1]
    cs+=1
#    if cs%1000==0:
    print("pw",cs,len(pw),pw)

cs=1
ll=0
while ll<100000000000000:
    ll+=(cs-1)*2
    cs+=1
    if ll%1000000==0:
        print("ttt",ll)

print("fff",seed,pwstart,pwlen,pw,len(pw))
p1=pw[pwstart-1:pwstart+pwlen-1]
print("1:",p1)
print("2:",p2)
