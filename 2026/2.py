#lang python
with open("2026/inputs/input2.txt", "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file]

    def distance(next_c, old_pointer):
        roy = "roygbv"
        pointer = old_pointer
        pointer += 1
        while roy[(pointer % 6)] != next_c:
            pointer += 1
        return pointer - old_pointer

    part1 = 0
    for c in lines[0]:
        part1 += distance(c, part1)
    print("part1:", part1)



    from collections import Counter
    input_c = Counter(lines[0])

    def dfs(counter, acc):
        if len(counter) == 0:
            return acc

        max_d = -1
        k = ""
        for key in counter:
            d = distance(key, acc)
            if d > max_d:
                max_d = d
                k = key

        counter[k] -= 1
        if counter[k] == 0:
            del counter[k]
        return dfs(counter, acc + max_d)
    print("part2:", dfs(input_c, 0))
