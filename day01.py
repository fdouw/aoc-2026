#!/usr/bin/env python

from collections import Counter


def day01():
    with open("inputs/01.txt") as f:
        counter = list(map(lambda t: int(t[0]), Counter(f.readlines()).most_common()))
        part1 = counter[0] * counter[1] * counter[2]
        part2 = counter[-1] * counter[-2] * counter[-3]
        print(f"{part1 = }\n{part2 = }")


if __name__ == "__main__":
    day01()
