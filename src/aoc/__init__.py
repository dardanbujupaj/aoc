import sys
import time
from datetime import date
from importlib import import_module
from pathlib import Path
from types import ModuleType

day = int(sys.argv[1]) if len(sys.argv) > 1 else date.today().day
year = int(sys.argv[2]) if len(sys.argv) > 2 else date.today().year

print(f"AOC {year} day {day}")

module: ModuleType

try:
    module = import_module(f"{year}.{day}")
except ModuleNotFoundError:
    print("Bootstrap solution")
    file = Path(f"src/{year}/{day}.py")
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(f"""
from api import get_input

puzzle_input = get_input({year}, {day})

def part1() -> None:
    pass

def part2() -> None:
    pass
""")

    module = import_module(f"{year}.{day}")


def both():
    part1()
    part2()


def part1():
    print("\nPart 1")
    start = time.perf_counter()
    module.part1()
    end = time.perf_counter()
    print(f"Elapsed: {end - start:.6f} s")


def part2():
    print("\nPart 2")
    start = time.perf_counter()
    module.part2()
    end = time.perf_counter()
    print(f"Elapsed: {end - start:.6f} s")
