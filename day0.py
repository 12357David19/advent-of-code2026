import sys
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "day0-input.txt"


def parse(text: str) -> list[int]:
    return [int(line) for line in text.split()]


def part1(data: list[int]):
    return None


def part2(data: list[int]):
    # TODO
    return None


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else INPUT_FILE
    data = parse(path.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
