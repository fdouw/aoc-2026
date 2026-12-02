#!/usr/bin/env python


def day02():
    table = {
        "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
        "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
        "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
        "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
        "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
        "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
    }
    cur = "r"
    dist = 0
    seen = set()
    with open("inputs/02.txt") as f:
        txt = f.read().strip()
        # txt = "rybryb"  # debug, ans=32
        # txt = "rvvvbg"  # debug, ans=33
        # txt = "roygbvroygbvroygbv"  # debug, ans=103
        total = len(txt)
        for c in txt:
            dist += table[cur][c]
            cur = c
            seen.add(c)

    print(f"part1 = {dist}")

    part2 = (total - len(seen)) * 6
    cur = "r"
    for nxt in "rvbgyo":
        if nxt in seen:
            seen.remove(nxt)
            part2 += table[cur][nxt]
            cur = nxt

    print(f"{part2 = }")


if __name__ == "__main__":
    day02()
