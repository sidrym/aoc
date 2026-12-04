#lang python
with open("2026/inputs/input4.txt", "r", encoding="utf-8") as file:
    lines = [[c for c in line.strip()] for line in file]

    def satisfies(pattern, barcode):
        comparison = []
        while len(comparison) < len(barcode):
            comparison += pattern
        comparison = comparison[:len(barcode)]
        for i in range(len(barcode)):
            if barcode[i] != '?' and barcode[i] != comparison[i]:
                return False
        return True

    roygbiv = {'r', 'o', 'y', 'g', 'b', 'v'}


    def getmin(line):
        tries = set()
        tries.add("")
        for i, c in enumerate(line):
            print(i)
            newtries = set()
            for t in tries:
                if c == '?':
                    for nc in roygbiv:
                        newtry = t + nc
                        if satisfies(newtry, line):
                            return len(newtry)
                        newtries.add(newtry)

                else:
                    newtry = t + c
                    if satisfies(newtry, line):
                        return len(newtry)
                    newtries.add(newtry)
            for t in newtries:
                tries.add(t)
        return 0

    part1 = 0
    for line in lines:
        part1 += getmin(line)


    print("part1:", part1)

    bigline = "".join(["".join(line) for line in lines])
    print(bigline)
    print(len(bigline))
    print("part2:", getmin(bigline))
