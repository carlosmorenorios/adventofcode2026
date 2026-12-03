"""Advent of Code 2026 - Day 1."""

import sys
from pathlib import Path

RESOURCES = Path(__file__).resolve().parent.parent / "resources"


def parse(text: str):
    return text.splitlines()


def part1(data) -> int:
    things = {x: data.count(x) for x in data}
    thing_and_times = things.items()
    b = sorted(thing_and_times, key=lambda x: x[1], reverse=True)
    return int(b[0][0]) * int(b[1][0]) * int(b[2][0])


def part2(data) -> int:
    things = {x: data.count(x) for x in data}
    thing_and_times = things.items()
    b = sorted(thing_and_times, key=lambda x: x[1])
    return int(b[0][0]) * int(b[1][0]) * int(b[2][0])


def main() -> None:
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    data = parse((RESOURCES / filename).read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
