# Advent of Code 2026

Solutions for [Advent of Code 2026](https://adventofcode.com/2026), in any language.

## Layout

```
dayNN/
  resources/          # shared by every language
    description.md    # puzzle description (part 1 + part 2)
    input.txt         # personal puzzle input
    example.txt       # example input from the puzzle text
  python/             # one folder per language
    solution.py
```

Each solution reads its input from `../resources/`, so every language shares the same files.

## Running

```sh
python3 day01/python/solution.py                 # uses resources/input.txt
python3 day01/python/solution.py example.txt     # any file in resources/
```
