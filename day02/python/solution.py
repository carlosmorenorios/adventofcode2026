"""Advent of Code 2026 - Day 2."""

import sys
from pathlib import Path
from collections import Counter

RESOURCES = Path(__file__).resolve().parent.parent / "resources"
WAYPOINTS = "roygbv"


def parse(text: str) -> list[str]:
    return text.splitlines()


def part1(data: list[str]) -> int:
    initial_letter = WAYPOINTS[0]
    program = data[0]
    long_waypoints = "".join(WAYPOINTS * len(program))
    remaining_waypoints = long_waypoints.split(initial_letter, 1)[1]
    steps = 0
    for chr in program:
        chunks = remaining_waypoints.split(chr, 1)
        if len(chunks) == 1:
            continue
        remaining_waypoints = chunks[1]
        step = len(chunks[0]) + 1
        steps += step
    return steps


def calc_steps(waypoints: str, chr: str) -> int:
    chunks = waypoints.split(chr, 1)
    if len(chunks) == 1:
        return 0
    return len(chunks[0]) + 1


def calc_next_character(waypoints: str, program: str, counts: Counter) -> int:
    max = 0
    max_key = ""
    for key, value in counts.items():
        if( value > 0):
            steps = calc_steps(waypoints, key)
            if steps > max:
                max_key = key
                max = steps
    return max_key


def part2(data: list[str]) -> int:
    initial_letter = WAYPOINTS[0]
    program = data[0]
    long_waypoints = "".join(WAYPOINTS * len(program))
    remaining_waypoints = long_waypoints.split(initial_letter, 1)[1]
    steps = 0
    counts = Counter(program)
    while counts.total() > 0:
        chr = calc_next_character(remaining_waypoints, program, counts)
        counts.subtract(chr)
        chunks = remaining_waypoints.split(chr, 1)
        if len(chunks) == 1:
            continue
        remaining_waypoints = chunks[1]
        step = len(chunks[0]) + 1
        steps += step
    return steps


def main() -> None:
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    data = parse((RESOURCES / filename).read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
