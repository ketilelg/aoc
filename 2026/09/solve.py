import sys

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


Changed = True
while Changed:
    print("\n\nround")
    Changed = False
    for y in range(1, h + 1):
        for x in range(1, w + 1):
            print(pcb[y][x], end="")
            if pcb[y][x] == ".":
                if testit(x, y, "", r"7J-", "", r"FL-") or testit(
                    x, y, r"JL- ", "", r"7F- ", ""
                ):
                    pcb[y][x] = "-"
                    Changed = True
                elif (pcb[y - 1][x] in r"F7|" and pcb[y + 1][x] in r"JL|") or (
                    pcb[y][x - 1] in r" #LJ|" and pcb[y][x + 1] in r" #FL|"
                ):
                    pcb[y][x] = "|"
                    Changed = True
                elif (pcb[y - 1][x] in r" #LJ" and pcb[y][x - 1] in r" #J7") or (
                    pcb[y + 1][x] in r"|LJ" and pcb[y][x + 1] in r"-J7"
                ):
                    pcb[y][x] = "F"
                    Changed = True
                elif (pcb[y - 1][x] in r" #LJ" and pcb[y][x + 1] in r" #FL") or (
                    pcb[y + 1][x] in r"|JL" and pcb[y][x - 1] in r"FL-"
                ):
                    pcb[y][x] = "7"
                    Changed = True
                elif (pcb[y + 1][x] in r" #7F" and pcb[y][x - 1] in r" #F7") or (
                    pcb[y - 1][x] in r"|7F" and pcb[y][x + 1] in r"-J7"
                ):
                    pcb[y][x] = "L"
                    Changed = True
                elif testit(x, y, "", r" #FL", r" #7F", "") or testit(
                    x, y, r"7F|", "", "", r"-L7"
                ):
                    pcb[y][x] = "J"
                    Changed = True

        print()

print("scoring")
scores = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
for y in range(1, h + 1):
    for x in range(1, w + 1):
        p = pcb[y][x]
        if p in scores:
            p1 += scores[p] * (1 + (y - 1) + ((x - 1) * 1000))
print("1:", p1)
print("2:", p2)
