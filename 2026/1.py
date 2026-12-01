#lang python
from collections import Counter

with open("input.txt", "r", encoding="utf-8") as file:
    lines = [int(line.strip()) for line in file]
    results = sorted(Counter(lines).items(), key=lambda x: x[1], reverse=True)
    mult = 1
    for (k, v) in results[:3]:
        mult *= k

    print("part 1", mult)

    mult = 1
    for (k, v) in results[-3:]:
        mult *= k

    print("part 1", mult)
