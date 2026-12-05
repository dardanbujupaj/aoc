from api import get_input
from utils import griderator

input = get_input(2026, 3)


def parse_input(input: str) -> list[list[bool]]:
    return [[char == "#" for char in line] for line in input.splitlines()]


def part1() -> None:
    print("part1")
    grid = parse_input(input)

    squares = 0

    for x, y in griderator(len(grid[0]), len(grid)):
        if not grid[y][x]:
            continue

        for size in range(1, min(len(grid) - y, len(grid[0]) - x)):
            if grid[y + size][x] and grid[y][x + size] and grid[y + size][x + size]:
                squares += 1

    print(squares)


def part2() -> None:
    print("part2")
    trees: list[tuple[int, int]] = []

    for y, line in enumerate(input.splitlines()):
        for x, char in enumerate(line):
            if char == "#":
                trees.append((x, y))

    treeset = set(trees)

    squares = 0

    for index, p1 in enumerate(trees):
        for p2 in [
            tree for tree in trees if tree[0] > p1[0] and tree[1] >= p1[1]
        ]:  # only need to check trees to the right and at least same y
            (x1, y1) = p1
            (x2, y2) = p2

            # rotation offset base off pair
            dx = x2 - x1
            dy = y2 - y1

            # apply rotation
            p3 = (x1 - dy, y1 + dx)
            p4 = (x1 + dx - dy, y1 + dx + dy)

            # check if trees exist
            if p3 in treeset and p4 in treeset:
                # print(p1, p2, p3, p4)
                squares += 1

    print(squares)
