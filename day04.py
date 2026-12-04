#!/usr/bin/env python


def find_pattern(barcode: str) -> str:
    i_pat = 0  # pointer in the pattern
    pat = [barcode[0]]
    i_line = 0
    while i_line < len(barcode):
        if i_pat == len(pat):
            # reached the end of the pattern, either match a new iteration, or extend the pattern
            if pat[0] == barcode[i_line] or barcode[i_line] == "?":
                i_pat = 1
            elif pat[0] == "?":
                pat[0] = barcode[i_line]
                i_pat = 1
            else:
                i_pat = 0
                pat = list(barcode[: len(pat) + 1])  # Reset including wildcards, because their assignment may change
                # reset i_line to just after the pattern, because we may have to check the matching again due to wildcards
                i_line = len(pat) - 1  # Compensate the increment at the end
        elif pat[i_pat] == barcode[i_line] or pat[i_pat] == "?" or barcode[i_line] == "?":
            if pat[i_pat] == "?":
                pat[i_pat] = barcode[i_line]
            i_pat += 1
        else:
            # no match, extend the pattern
            i_pat = 0
            pat = list(barcode[: len(pat) + 1])
            i_line = len(pat) - 1
        i_line += 1
    return pat


def day04():
    with open("inputs/04.txt") as f:
        part1 = sum(len(find_pattern(line.strip())) for line in f.readlines())
        f.seek(0)
        part2 = len(find_pattern(f.read().replace("\n", "")))
    print(f"{part1 = }")
    print(f"{part2 = }")


if __name__ == "__main__":
    day04()
