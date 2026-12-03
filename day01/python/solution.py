"""Advent of Code 2026 - Day 1."""

import sys
from pathlib import Path
from collections import Counter

RESOURCES = Path(__file__).resolve().parent.parent / "resources"


def parse(text: str):
    return text.splitlines()


def n_most_or_less_frequent(data, n, most_frequent=True) -> int:
    counts = Counter(data)
    return sorted(counts, key=lambda item: counts[item], reverse=most_frequent)[:n]


def part1(data) -> int:
    first, second, third = n_most_or_less_frequent(data, 3)
    return int(first) * int(second) * int(third)


def part2(data) -> int:
    first, second, third = n_most_or_less_frequent(data, 3, False)
    return int(first) * int(second) * int(third)


def main() -> None:
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    data = parse((RESOURCES / filename).read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
