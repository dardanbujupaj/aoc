from api import get_input

input = get_input(2026, 4)


def check(code: str, instructions: str) -> bool:
    if instructions == "":
        return False

    for index, c in enumerate(code):
        if c != "?" and c != instructions[index % len(instructions)]:
            return False

    return True

def shortest_instructions(code: str) -> str:

    for length in range(1, len(code) + 1):
        instructions = ""

        try:
            for index in range(length):
                if code[index] == "?":
                    # find all colors in code at repeating positions of this instruction index
                    recurrences = {code[i] for i in range(index, len(code), length)} - {
                        "?"
                    }

                    if len(recurrences) == 0:
                        # all ? -> doesn't matter
                        instructions += "?"
                    elif len(recurrences) == 1:
                        # only one color
                        instructions += next(iter(recurrences))
                    else:
                        # multiple colors -> this instruction length can't print the code
                        raise Exception("cancel")

                else:
                    instructions += code[index]

            if check(code, instructions):
                return instructions
        except:
            pass

    raise Exception("code not found")


def part1() -> None:
    print("part1")

    codes = input.splitlines()

    total = sum(len(shortest_instructions(code)) for code in codes)
    print(total)


def part2() -> None:
    print("part2")

    code = input.replace("\n", "")

    print(len(shortest_instructions(code)))
