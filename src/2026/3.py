from api import get_input
from utils import grid_contains, griderator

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
    grid = parse_input(input)

    squares = 0

    for x, y in griderator(len(grid[0]), len(grid)):
        if not grid[y][x]:
            continue

        for size in range(len(grid)):
            for dy in range(size):
                dx = size - dy

                p1 = (x + dx, y + dy)
                p2 = (
                    x - dy,
                    y + dx,
                )
                p3 = (x + dx - dy, y + dx + dy)

                if not grid_contains(grid, p1) or not grid_contains(grid, p2) or not grid_contains(grid, p3):
                    continue

                if (
                    grid[p1[1]][p1[0]]
                    and grid[p2[1]][p2[0]]
                    and grid[p3[1]][p3[0]]
                ):
                    # print(x, y, dx, dy)
                    # for py in range(len(grid)):
                    #     for px in range(len(grid)):
                    #         print("o" if (px, py) in {(x, y), p1, p2, p3} else ".", end="")
                    #     print()

                    squares += 1

    print(squares)
