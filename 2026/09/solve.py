import sys
from copy import deepcopy

with open(sys.argv[1] if (len(sys.argv) == 2) else "input") as f:
    inp = f.read().strip().split("\n")

p1 = p2 = 0

w = len(inp[0])
h = len(inp)

pcb = [[" "] * (w + 2)]

for l in inp:
    pcb.append([" "] + list(l) + [" "])
pcb.append([" "] * (w + 2))


def testit(x, y, u, r, d, l):
    return (
        (u == "" or pcb[y - 1][x] in u)
        and (r == "" or pcb[y][x + 1] in r)
        and (d == "" or pcb[y + 1][x] in d)
        and (l == "" or pcb[y][x - 1] in l)
    )


def fillit():
    global pcb
    Changed = True
    while Changed:
        if w < 20:
            print("\n\nround")
        Changed = False
        for y in range(1, h + 1):
            for x in range(1, w + 1):
                if w < 20:
                    print(pcb[y][x], end="")
                if pcb[y][x] == ".":
                    if testit(x, y, r"F7|", "", r"JL|", "") or testit(
                        x, y, "", r" #FL|", "", r" #7J|"
                    ):
                        pcb[y][x] = "|"
                        Changed = True
                    elif testit(x, y, "", r"7J-", "", r"FL-") or testit(
                        x, y, r"JL- #", "", r"7F- #", ""
                    ):
                        pcb[y][x] = "-"
                        Changed = True
                    elif testit(x, y, r" #LJ-", "", "", r" #J7|") or testit(
                        x, y, "", r"-J7", r"|LJ", ""
                    ):
                        pcb[y][x] = "F"
                        Changed = True
                    elif testit(x, y, r" #LJ-", r" #FL|", "", "") or testit(
                        x, y, "", "", r"|JL", r"FL-"
                    ):
                        pcb[y][x] = "7"
                        Changed = True
                    elif testit(x, y, "", "", r" #7F-", r" #|J7") or testit(
                        x, y, r"|7F", r"-J7", "", ""
                    ):
                        pcb[y][x] = "L"
                        Changed = True
                    elif testit(x, y, r"7F|", "", "", r"-LF") or testit(
                        x, y, "", r" #FL|", r" #7F-", ""
                    ):
                        pcb[y][x] = "J"
                        Changed = True
            if w < 20:
                print()


fillit()
print("scoring")


def scoreit():
    r = 1
    scores = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    for y in range(1, h + 1):
        for x in range(1, w + 1):
            p = pcb[y][x]
            if p in scores:
                r += scores[p] * (1 + (y - 1) + ((x - 1) * 1000))
    return r


p1 = scoreit()


def ndots():
    ss = 0
    for l in pcb:
        ss += l.count(".")
    return ss


dirs = {"-": ()}

opcb = deepcopy(pcb)


def pcbtest(x, y, dir):
    opcb = deepcopy(pcb)
    # finn enden av slangen (første "."), hvis ikke ".": detekter loops (liste av punkter?).
    # hvis loop: reset map, exit
    # for r in <mulige videre retninger, ikke inkl der man kom fra:
    # putt r på pos
    # prøv å fylle kartet igjen


while ndots() > 0:  # brettet ikke er fullt
    print("nd", ndots())
    pos = 1, 1  # (alltid F i 1,1) til "."
    startretning = "R"
    pcbtest(1, 1, "R")

    # start=(1,1), dir="R".
    # hvis kartet fullt: ferdig


print("1:", p1)  # 7713068989 too low
print("2:", p2)
