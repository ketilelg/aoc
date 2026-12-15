import sys

with open(sys.argv[1] if (len(sys.argv) == 2) else "input") as f:
    inp = f.read().strip().split("\n\n\n")

p1 = p2 = 0

rooms = {}
for l in inp:
    #    print("l", l)
    parts = l.split("\n\n")
    name = parts[0].split('"')[1]
    print("name", name)
    rooms[name] = {"rec": parts[1].split("\n"), "walls": parts[2].split("\n")}

# for r in rooms:
#     print("rr", r)
#     print("rec: ", rooms[r]["rec"])


print("1:", p1)
print("2:", p2)
