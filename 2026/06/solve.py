import sys
from collections import defaultdict,Counter
import re
from functools import cache
from copy import deepcopy


with open(sys.argv[1] if (len(sys.argv) == 2) else 'input') as f:
    inp = f.read().strip().split("\n")

p1=p2=0

# for l in inp:
#     print("l",l)

lightsd=defaultdict(list)

for l in inp:
    pl,ll=l.split("-")
    lll=ll.split(",")
    for light in lll:
        lightsd[light].append(pl)
        lightsd[pl].append(light)

lights=dict(lightsd)
l2=deepcopy(lightsd)
# print("lll",lights)

# for ll in lights:
#     print("ll",ll,lights[ll],len(lights[ll]))



while len(lights)>1:
    # fjern kanter.. før eller siden sitter man igjen med midten
    print("fff",len(lights))

    # for ll in lights:
    #     if len(lights[ll]) == 2:
    #         break
    # for rp in lights[ll]:
    #     print("rrr",rp,ll)
    #     lights[rp].remove(ll)
    # lights.pop(ll)
    

    lcopy=deepcopy(lights)
    for l in lights:
        if len(lights[l]) < 4:
#            print("removing",l,lights[l],len(lights[l]))
            for rp in lights[l]:
                if rp in lcopy:
                    lcopy[rp].remove(l)
            del lcopy[l] # ].pop(l)
    lights=deepcopy(lcopy)

p1=list(lights.keys())[0]
print("1:",p1)


# tomt kart, 100x100 burde være rikelig. 

lmap = [["0"] * 100 for i in range(100)]
useds=set()
mid=p1
ss=lmap[50][50]=mid
useds.add(ss)
ss=lmap[50][49]=l2[mid][3]
useds.add(ss)
ss=lmap[51][50]=l2[mid][2]
useds.add(ss)
ss=lmap[50][51]=l2[mid][0]
useds.add(ss)
ss=lmap[49][50]=l2[mid][1]
useds.add(ss)

def printm(sx,ex,sy,ey):
    print("---")
    for y in range(sy,ey):
        for x in range(sx,ex):
            print(f"{lmap[x][y]:>5}",end="")
        print("")

def filler(x,y):

    if lmap[x][y] in ["1","2","3","2026"]:
        print("hmm",x,y,lmap[x][y])
    this=lmap[x][y]
    for xx in range(x-1,x+2):
        for yy in range(y-1,y+2):
#            printm(45,55,45,55)
            if lmap[xx][yy]=="0":
                print("possible new",xx,yy)
                nnei=0
                nset=set()
                nlist=[]
                for nn in lmap[xx-1][yy],lmap[xx+1][yy],lmap[xx][yy-1],lmap[xx][yy+1]:
                    print("nn",nn)
                    if int(nn)>0:
                        nnei+=1
                        nlist.append(nn)
                print("nnei",nnei,xx,yy,this,nset,nlist)
                if nnei==2:
                    s1=set(l2[nlist[0]])
                    s2=set(l2[nlist[1]])
                    nset=s1&s2-useds
                    print("ssss",s1,s2,nset)
#                    allneighs=set(l2[lmap[xx-1][yy]]+l2[lmap[xx+1][yy]]+l2[lmap[xx][yy-1]]+l2[lmap[xx][yy+1]])

#                    while this in allneighs:
#                        allneighs.remove(this)
#                    fa = Counter(allneighs)
#
#                    res = sorted(allneighs, key=lambda x: -fa[x])

#                    print("l2",allneighs,res,fa,res[0])
                    vv=list(nset)[0]
                    print("l2",nset,vv)
                    lmap[xx][yy]=vv
                    if lmap[xx][yy] in ["1","2","3","2026"]:
                        print("hmm2",xx,yy,lmap[xx][yy])
                    useds.add(vv)
#                    filler(xx,yy)

    for xx in range(x-1,x+2):
        for yy in range(y-1,y+2):
            printm(35,65,35,65)
            if lmap[xx][yy]!="0":
                print("3?",xx,yy)
                nnei=0
                nset=[]
                for nnp in [(xx-1,yy),(xx+1,yy),(xx,yy-1),(xx,yy+1)]:
                #lmap[xx-1][yy],lmap[xx+1][yy],lmap[xx][yy-1],lmap[xx][yy+1]:
                    nn=lmap[nnp[0]][nnp[1]]
                    print("nn",nn)
                    if int(nn)>0:
                        nnei+=1
                    else:
                        nulp=nnp
                    
                print("nnei",nnei,xx,yy)
                if nnei==3:
                    myneighs=[lmap[xx-1][yy],lmap[xx+1][yy],lmap[xx][yy-1],lmap[xx][yy+1]]
                    print("myn",myneighs)
                    # myneighs.remove("0")

                    newnei=sorted(set(l2[lmap[xx][yy]])-set(myneighs))
                    if len(newnei)>0:
                        print("mmmm",l2[lmap[xx][yy]],newnei)
                    
#                    allneighs=l2[lmap[xx-1][yy]]+l2[lmap[xx+1][yy]]+l2[lmap[xx][yy-1]]+l2[lmap[xx][yy+1]]
#                    while this in allneighs:
#                        allneighs.remove(this)
#                    fa = Counter(allneighs)
#
#                    res = sorted(allneighs, key=lambda x: -fa[x])
#
#                    print("l2",allneighs,res,fa,res[0])
                        lmap[nulp[0]][nulp[1]]=newnei[0]
                        useds.add(newnei[0])
                        filler(nulp[0],nulp[1])


# sx=50
# sy=50
# dirs=[(1,0),(0,1),]
# for 
filler(50,50)


print("2:",p2)
