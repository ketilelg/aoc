import re
import sys
from collections import defaultdict
# from sympy import solve,symbols


with open(sys.argv[1] if (len(sys.argv) == 2) else "input") as f:
    inp = f.read().strip().split("\n")

p1 = p2 = 0

instr = dict()
betweensl = defaultdict(list)
betweensr = defaultdict(list)
froms = defaultdict(list)

for l in inp:
    #    print("l",l)
    n, p = l.split(" is ")
    instr[n] = p
    ii = p.split(" ")
    if ii[0] == "between":
        betweensl[ii[1]].append((n, ii[3]))
        betweensr[ii[3]].append((ii[1], n))
    elif ii[1] == "from":
        froms[ii[2]].append((n, ii[0]))

# print("ii",instr)

# print("fff",froms)
# print("bbb",betweensl)
# print("bbr",betweensr)


def findloc(n):
    if n in instr:
        ii = instr[n].split(" ")
        #        print("fl",n,ii)
        if ii[0] == "at":
            x, y = ii[1].split(",")
            return int(x), int(y)
        elif ii[0] == "between":
            if ii[1] in instr:
                x1, y1 = map(int, findloc(ii[1]))
            if ii[3] in instr:
                x2, y2 = map(int, findloc(ii[3]))
            return (x1 + x2) // 2, (y1 + y2) // 2
        else:
            rx, ry = map(int, ii[0].split(","))
            print("fl",rx,ry,ii[2])
            x, y = findloc(ii[2])
            return rx + x, ry + y
    else:
        print("findlocnn",n)
        return 0,0

p1x, p1y = findloc("SHOVEL")

print("1:", p1x, p1y)

ni = inp
Changed = True
while Changed:
    Changed = False
    print("round\n")
    for i, l in enumerate(inp):
#        print("l", i, l)
        n, p = l.split(" is ")
        instr[n] = p
        ii = p.split(" ")
        if ii[0] == "at":
            for ix, ll in enumerate(inp):
                nl = re.sub(r"\b" + n + r"\b", ii[1], ll)
                if nl != ll:
                    print("llx", ll, "--", nl)
                    ni[ix] = nl
                    Changed = True
        elif ii[1] == "from":
#            print("fff", n, ii)
            if n=="SHOVEL":
                print("SHOVEL!",ii)
            if "," not in ii[2] and "," in n:
                x1, y1 = map(int, n.split(","))
                x2, y2 = map(int, ii[0].split(","))
                tx = x1 + x2
                ty = y1 + y2
                npos = f"{tx},{ty}"
                for ix, ll in enumerate(inp):
                    nl = re.sub(r"\b" + ii[2] + r"\b", npos, ll)
                    if nl != ll:
                        print("llxf", ll, "--", nl)
                        ni[ix] = nl
                        Changed = True
            elif "," in ii[2] and "," not in n:
                x1, y1 = map(int, ii[2].split(","))
                x2, y2 = map(int, ii[0].split(","))
                tx = x1 + x2
                ty = y1 + y2
                npos = f"{tx},{ty}"
                if n=="SHOVEL":
                    print("SHOVEL at ",npos)
                print("fff2")
                for ix, ll in enumerate(inp):
                    nl = re.sub(r"\b" + n + r"\b", npos, ll)
                    if nl != ll:
                        print("llxf2", ll, "--", nl)
                        ni[ix] = nl
                        Changed = True
        elif ii[0]=="between":
#            print("fff", n, ii)
            if "," not in ii[3] and "," in n and "," in ii[1]:
                x1, y1 = map(int, n.split(","))
                x2, y2 = map(int, ii[1].split(","))
                tx = (2*x1) - x2
                ty = (2*y1) - y2 #omgjør regning
                npos = f"{tx},{ty}"
                if ii[3]=="X":
                    print("X is at ",npos)
                    exit()
                for ix, ll in enumerate(inp):
                    nl = re.sub(r"\b" + ii[3] + r"\b", npos, ll)
                    if nl != ll:
                        print("llxb1", ll, "--", nl)
                        ni[ix] = nl
                        Changed = True
            elif "," in ii[3] and "," not in n and "," in ii[1]:
                x1, y1 = map(int, ii[3].split(","))
                x2, y2 = map(int, ii[1].split(","))
                tx = int((x1 + x2)/2)
                ty = int((y1 + y2)/2)
                npos = f"{tx},{ty}"
                print("fff2")
                for ix, ll in enumerate(inp):
                    nl = re.sub(r"\b" + n + r"\b", npos, ll)
                    if nl != ll:
                        print("llxb2", ll, "--", nl)
                        ni[ix] = nl
                        Changed = True
            elif "," in ii[3] and ","  in n and "," not in ii[1]:
                x1, y1 = map(int, n.split(","))
                x2, y2 = map(int, ii[3].split(","))
                tx = (2*x1) - x2
                ty = (2*y1) + y2
                npos = f"{tx},{ty}"
                print("fff2")
                for ix, ll in enumerate(inp):
                    nl = re.sub(r"\b" + ii[1] + r"\b", npos, ll)
                    if nl != ll:
                        print("llxb3", ll, "--", nl)
                        ni[ix] = nl
                        Changed = True


    inp = ni.copy()


for l in inp:
    print("i: ",l)
    ll=l.split(" ")
#    if ll[2]

for nn in ["STK","QQM","SHOVEL","CVJS","KDFWQ","QG","TBMM","PH"]:
    print("nn",nn,findloc(nn))

# print("inp", ni)


print("2:", p2)