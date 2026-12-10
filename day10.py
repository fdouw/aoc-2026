#!/usr/bin/env python

from collections import deque
from queue import PriorityQueue
from pprint import pprint

INF = 10_000_000


def get_priority_item(step: int, robots: tuple, distances: dict) -> tuple:
    return (step + max((distances[bot] for bot in robots)), step, robots)


with open("inputs/10.txt") as f:
    instructions = []
    for region_data in f.read().split("\n\n"):
        # Read the data
        crystals = set()
        shelters = []
        robots = []
        for y, line in enumerate(region_data.splitlines()):
            for x, block in enumerate(line.strip()):
                if block == "#":
                    crystals.add(complex(x, y))
                elif block == "@":
                    robots.append(complex(x, y))
                elif block == "S":
                    shelters.append(complex(x, y))
                # else block == "." aka empty

        # find shortest paths
        instructions.append(0)
        for bot in robots:
            q = deque(((0, bot),))
            visited = set()
            while q:
                dist, z = q.popleft()
                visited.add(z)
                if z in shelters:
                    # print(f"{dist = }")
                    instructions[-1] += dist
                    break
                else:
                    for delta in (-1j, +1, +1j, -1):
                        if z + delta not in visited and z + delta not in crystals:
                            q.append((dist + 1, z + delta))
        # print(f"---")

    # pprint(instructions)
    part1 = 1
    for x in instructions:
        part1 *= x
    print(f"{part1 = }")

# Part 2
with open("inputs/10.txt") as f:
    instructions = []
    for region_data in f.read().split("\n\n"):
        # Read the data
        crystals = set()
        shelters = []
        robots = []
        distances = dict()
        for y, line in enumerate(region_data.splitlines()):
            for x, block in enumerate(line.strip()):
                if block == "#":
                    crystals.add((x, y))
                elif block == "@":
                    robots.append((x, y))
                    distances[(x, y)] = INF
                elif block == "S":
                    shelters.append((x, y))
                    distances[(x, y)] = 0
                else:  # block == "." aka empty
                    distances[(x, y)] = INF

        # Dijkstra to have a heuristic later on
        updated = True
        while updated:
            updated = False
            for z, d in distances.items():
                for delta in ((0, -1), (1, 0), (0, 1), (-1, 0)):
                    nb = (z[0] + delta[0], z[1] + delta[1])
                    if nb in distances and distances[nb] + 1 < distances[z]:
                        distances[z] = distances[nb] + 1
                        updated = True

        # find shortest paths
        instructions.append(0)

        pq = PriorityQueue()
        pq.put(get_priority_item(0, tuple(robots), distances))
        visited = set()
        while pq:
            _, step, robots = pq.get()
            if robots in visited:
                continue
            elif all((bot in shelters for bot in robots)):
                # All robots are in a shelter
                pprint(f"Solved a region! ({step} steps)")
                instructions[-1] += step
                break
            else:
                visited.add(robots)
                for delta in ((0, -1), (1, 0), (0, 1), (-1, 0)):
                    pq.put(
                        get_priority_item(
                            step + 1,
                            tuple(
                                (
                                    (
                                        bot
                                        if (bot[0] + delta[0], bot[1] + delta[1]) in crystals
                                        else (bot[0] + delta[0], bot[1] + delta[1])
                                    )
                                    for bot in robots
                                )
                            ),
                            distances,
                        )
                    )

    pprint(instructions)
    part2 = 1
    for x in instructions:
        part2 *= x
    print(f"{part2 = }")
