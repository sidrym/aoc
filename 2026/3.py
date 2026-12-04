#lang python
with open("2026/inputs/input3.txt", "r", encoding="utf-8") as file:
    lines = [[c for c in line.strip()] for line in file]

    squares = set()
    for r in range(len(lines)):
        for c1 in range(len(lines[0])):
            if lines[r][c1] != '#': continue
            for c2 in range(c1+1, len(lines[0])):

                if c2-c1+r >= len(lines):
                    continue
                if lines[r][c2] != '#': continue
                if lines[r+(c2-c1)][c1] == '#' and lines[r+(c2-c1)][c2] == '#':
                    squares.add((r, c1, c2))

    print("part1:", len(squares))
    squares_len = len(squares)
    squares = []
    # above checks to right on same col
    for r1 in range(len(lines)):
        for c1 in range(len(lines[0])):
            if lines[r1][c1] != '#': continue
            for r2 in range(r1+1, len(lines)):
                for c2 in range(c1+1, len(lines[0])):
                    if lines[r1][c1] == '#' and lines[r2][c2] == '#':
                        x = c2-c1
                        y = r1-r2
                        blx, bly = r1+x, c1+y
                        brx, bry,  = r2+x, c2+y

                        if blx >= 0 and blx < len(lines) and bly >= 0 and bly < len(lines[0]) and \
                            brx >= 0 and brx < len(lines) and bry >= 0 and bry < len(lines[0]) and \
                            lines[brx][bry] == '#' and lines[blx][bly] == '#':
                                squares.append([(r1, c1), (r2, c2), (brx, bry), (blx, bly)])

                        # top left edge: r1, c1
                        # mid right: r2, c2
                        # bottom left: c1 - c2
                        # (r2 - r1), (c2 - c1)
                        # bottom left:
"""
(0, 4) +2, -4 = 2, 0
....#..
.......
#...... want: (2, 0)
.......
......# (4, 6)
.......
..#....want: (6, 2)
"""
            # check down and to the right
print("part2:", len(squares) + squares_len)

""" #(2,1) (3, 3)
..#....
....#..
.x....#
...x...
#....#. want (4, 0) (5, 2)
..#....
....#..
"""
# bottom left:
# r1, c1
# r2, c2
# 2 = c2 - c1
# -1 = r2 - r1
#
