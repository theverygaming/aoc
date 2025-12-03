with open("example.txt") as f:
    lines = f.readlines()

dial = 50
sol_p1 = 0
sol_p2 = 0
for line in lines:
    dir = line[:1]
    n = int(line[1:])
    print(f"---{dir}{n}")
    match dir:
        case "L":
            dial -= n
        case "R":
            dial += n
    print(dial)
    if dial <= 0:
        sol_p2 += (abs(dial)+100) // 100
    if dial > 99:
        sol_p2 += dial // 100
    # rollover
    dial = dial % 100
    if dial == 0:
        sol_p1 += 1
    print(f"d: {dial} p1: {sol_p1} p2: {sol_p2}")

print(f"part1: {sol_p1}\npart2: {sol_p2}")
