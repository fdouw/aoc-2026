#!/usr/bin/env python

trees = set()
square_count = 0

with open("inputs/03.txt") as f:
    for y, line in enumerate(f.readlines()):
        for x, c in enumerate(line.strip()):
            if c == "#":
                # 🌲!
                trees.add((x, y))
                # Find other trees on the diagonal
                for d in range(1, min(x, y) + 1):
                    if (x - d, y - d) in trees and (x - d, y) in trees and (x, y - d) in trees:
                        square_count += 1

# Start with the count of aligned squares, then only count askew squares for part 2
square_count2 = square_count
for x, y in trees:
    for p, q in trees:
        if p < x and q < y:
            a = y - q
            b = x - p
            if (p + a, q - b) in trees and (x + a, y - b) in trees:
                square_count2 += 1

print(f"Part1 = {square_count}")
print(f"Part2 = {square_count2}")
