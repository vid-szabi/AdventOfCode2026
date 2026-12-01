# Advent of Code 2026 - Day 1: Dusty Shed
# adventofcode.com/2026

from pathlib import Path
import sys
from collections import Counter  # For counting hashable items


def parse_input(puzzle_input):
    """Parse input."""
    return [int(line) for line in puzzle_input.splitlines()]


def part1(data):
    """Solve part1."""

    frequency = Counter(data)
    most_common_ids = frequency.most_common(3)

    product = 1
    for key, _ in most_common_ids:
        product *= key

    return product


def part2(data):
    """Solve part2."""

    frequency = Counter(data)
    least_common_ids = frequency.most_common()[:-4:-1]

    product = 1
    for key, _ in least_common_ids:
        product *= key

    return product


def solve(puzzle_input):
    data = parse_input(puzzle_input)
    yield part1(data)
    yield part2(data)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(f"\n{path}:")
        solutions = solve(puzzle_input=Path(path).read_text().rstrip())
        print("\n".join(str(solution) for solution in solutions))
