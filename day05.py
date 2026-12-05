#!/usr/bin/env python

from functools import reduce
from itertools import chain, product
from pprint import pprint

APP = 1
MUL = 2
DIV = 4
REP = 8
OCT = 16
BCK = 32


def read_op(button_txt: str) -> tuple:
    if button_txt == "oct":
        return (OCT,)
    elif button_txt == "bksp":
        return (BCK,)
    elif button_txt[0] == "/":
        return (DIV, int(button_txt[1]))
    elif button_txt[0] == "*":
        return (MUL, int(button_txt[1]))
    elif button_txt[1:3] == "->":
        return (REP, button_txt[0], button_txt[3])
    else:
        return (APP, int(button_txt[0]))


def process_op(num: int, op: tuple) -> int:
    # print(f"[process_op] {op = }, {num = }")
    if op[0] == APP:
        return num * 10 + op[1]
    elif op[0] == MUL:
        return num * op[1]
    elif op[0] == DIV:
        return num // op[1]
    elif op[0] == REP:
        return int(str(num).replace(op[1], op[2]))
    elif op[0] == OCT:
        return int(oct(num)[2:])
    elif op[0] == BCK:
        return num // 10


def process_seq(op_seq, num=0) -> int:
    # print(f"[process_seq] {op_seq = }, {num = }")
    return reduce(process_op, op_seq, num)


def apply_ops(ops, nums={0}) -> set:
    # Apply each operator to each starting number and filter out results exceeding 4 digits
    return set(filter(lambda n: n < 10_000, (process_op(n, op) for n in nums for op in ops)))


def day05():
    with open("inputs/05.txt") as f:
        button_data = f.read().strip().replace("] [", ",").replace("[", "").replace("]", "").split(",")

    ops = [read_op(button) for button in button_data]

    vals = set(process_seq(op_seq) for op_seq in chain(product(ops, repeat=2), product(ops, repeat=3)))
    vals.update({0}, set(process_op(0, op) for op in ops))
    print(f"part1 = {sum(vals)}")

    current = {0}
    seen = set()
    while len(current) > 0:
        current = apply_ops(ops, current) - seen
        seen |= current
    print(f"part2 = {sum(seen)}")


if __name__ == "__main__":
    day05()
