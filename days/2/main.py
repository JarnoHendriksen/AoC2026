import argparse as ap
from functools import cmp_to_key


def parse_input(file_name: str) -> str:
    with open(file_name, "r") as file:
        result = file.readline().rstrip()

    return result


def step_size(pos: str, dest: str):
    sequence = "roygbv"
    posIdx = sequence.index(pos)
    destIdx = sequence.index(dest)

    if posIdx == destIdx:
        return len(sequence)
    elif posIdx > destIdx:
        return (len(sequence)) - (posIdx - destIdx)
    else:
        return (destIdx - posIdx)


def cmp_steps(a: str, b: str) -> int:
    precedence = {"r": 0, "o": 5, "y": 4, "g": 3, "b": 2, "v": 1}
    if not a in precedence or not b in precedence:
        return 0

    return precedence[a] - precedence[b]


def main(input_path: str) -> None:
    waypoints: str = parse_input(input_path)
    print(waypoints)

    part1 = 0
    currentPos = "r"

    for x in waypoints:
        part1 += step_size(currentPos, x)
        currentPos = x

    sorted_waypoints = sorted(waypoints, key=cmp_to_key(cmp_steps))
    print(sorted_waypoints)

    part2 = 0
    currentPos = "r"

    for x in sorted_waypoints:
        part2 += step_size(currentPos, x)
        currentPos = x

    print(f"{part1} {part2}")


if __name__ == "__main__":
    parser = ap.ArgumentParser()
    parser.add_argument("input_path", help="Path to input txt file")
    args = parser.parse_args()

    main(args.input_path)
