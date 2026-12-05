import sys
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "day1-input.txt"


def parse(text: str) -> list[int]:
    return [int(line) for line in text.split()]


def part1(data: list[int]):
    # 1. Identify the first 3 most common IDs
    # 2. Multiply together
    set_data = set(sorted(data))
    counter_dict = dict.fromkeys(set_data)
    
    for x in set_data:
        counter_dict[x] = len([a for a in data if a == x])


    top_three = sorted(counter_dict.items(), key=lambda item: item[1])[:3]
    answer = top_three.pop()[0]
    for number,freq in top_three:
        answer *= number

    
    return answer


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
