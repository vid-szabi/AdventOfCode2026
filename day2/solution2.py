# Advent of Code 2026 - Day 2: Fulminating Farmland
# adventofcode.com/2026

from pathlib import Path
import sys

waypoints = "roygbv"


def parse_input(puzzle_input):
    """Parse input."""
    return puzzle_input


def part1(data):
    """Solve part1."""

    distance = 0
    current_pos = 0
    for instruction in data:
        if current_pos == len(waypoints):
            current_pos = 0

        if waypoints[current_pos] == instruction:
            distance += len(waypoints)
        else:
            new_pos = current_pos
            while new_pos < len(waypoints) and waypoints[new_pos] != instruction:
                new_pos += 1

            distance += new_pos - current_pos

            if new_pos == len(waypoints):
                new_pos = 0
                while new_pos < len(waypoints) and waypoints[new_pos] != instruction:
                    new_pos += 1
                distance += new_pos

            current_pos = new_pos

    return distance


def part2(data):
    """Solve part2."""
    waypoints_priority = waypoints[0] + waypoints[:0:-1]

    penalty = 0
    for i, waypoint in enumerate(waypoints_priority):
        if waypoint in data:
            penalty = i

    return len(waypoints) * len(data) - penalty


def solve(puzzle_input):
    data = parse_input(puzzle_input)
    yield part1(data)
    yield part2(data)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(f"\n{path}:")
        solutions = solve(puzzle_input=Path(path).read_text().rstrip())
        print("\n".join(str(solution) for solution in solutions))
