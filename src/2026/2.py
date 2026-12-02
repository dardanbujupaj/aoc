from api import get_input

input = get_input(2026, 2)

waypoints = "roygbv"

def waypoint_distance(origin: str, target: str) -> int:
    offset = waypoints.find(origin)
    target_offset = waypoints.find(target)
    if target_offset > offset:
        return target_offset - offset
    else:
        return len(waypoints) - offset + target_offset

def part1() -> None:
    print("part1")

    distance = 0
    current = "r"

    for target in input.strip():

        distance += waypoint_distance(current, target)

        current = target

    print(distance)


def part2() -> None:
    print("part2")
    distance = 0
    current = "r"

    # current waypoint color is always best, then always the preceeding one
    for w in list(waypoints[0]) + list(reversed(waypoints[1:])):
        current_waypoint_count = input.count(w)

        if current_waypoint_count <= 0:
            continue

        distance += waypoint_distance(current, w)
        current = w

        if current_waypoint_count > 1:
            distance += len(waypoints) * (current_waypoint_count - 1)

    print(distance)

