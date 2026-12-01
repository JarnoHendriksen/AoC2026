
import argparse as ap
from functools import reduce


def parse_input(file_name: str) -> list[str]:
    result = []

    with open(file_name, "r") as file:
        result = file.readlines()
        result = list(map(lambda x: int(x.rstrip()), result))

    return result


def main(input_path: str) -> None:
    values: list[str] = parse_input(input_path)
    valDict: dict[int, int] = {}

    for v in values:
        if v in valDict:
            valDict[v] += 1
        else:
            valDict[v] = 1

    counts: list[tuple[int, int]] = list(zip(valDict.keys(), valDict.values()))
    counts.sort(key=lambda x: x[1], reverse=True)

    part1: int = reduce(lambda acc, cur: acc * cur,
                        [x[0] for x in counts[0:3]])
    part2: int = reduce(lambda acc, cur: acc * cur,
                        [x[0] for x in counts[-3:]])

    print(f"{part1} {part2}")


if __name__ == "__main__":
    parser = ap.ArgumentParser()
    parser.add_argument("input_path", help="Path to input txt file")
    args = parser.parse_args()

    main(args.input_path)
