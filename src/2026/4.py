from api import get_input

input = get_input(2026, 4)


def shortest_instructions(code: str) -> str:

    for length in range(1, len(code)):
        instructions = ""

        for index in range(length):
            # find all colors in code at repeating positions of this instruction index
            recurrences = {code[i] for i in range(index, len(code), length)} - {
                "?"
            }

            if len(recurrences) > 1:
                # more than one colore at repeating index, this length can't work
                break

            instructions += next(iter(recurrences), "?")

        else:
            return instructions

    return code


def part1() -> None:
    print("part1")

    codes = input.splitlines()

    total = sum(len(shortest_instructions(code)) for code in codes)
    print(total)


def part2() -> None:
    print("part2")

    code = input.replace("\n", "")

    print(len(shortest_instructions(code)))
