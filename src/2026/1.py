
from api import get_input
from functools import reduce

input = get_input(2026, 1)

def parse_input(raw: str) -> list[int]:
    return [int(n) for n in raw.splitlines()]

def part1() -> None:
    ids = parse_input(input)
    most_common = sorted(list(set(ids)), key=lambda n: ids.count(n), reverse=True)[0:3]
    prod = reduce(lambda a, b: a * b, most_common)
    print(prod)

def part2() -> None:
    ids = parse_input(input)
    least_common = sorted(list(set(ids)), key=lambda n: ids.count(n))[0:3]
    prod = reduce(lambda a, b: a * b, least_common)
    print(prod)
