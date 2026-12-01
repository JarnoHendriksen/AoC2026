import argparse as ap
import subprocess
from typing import Tuple
import os


def run_day(day: int, args: ap.Namespace) -> Tuple[int, int]:
    path_to_script = f"days/{day}/main.py"
    path_to_input = f"inputs/day{day}{"_test" if args.test_input else ""}.txt"

    results = []

    with open("output.txt", "wb") as output:
        with subprocess.Popen(args=["python", path_to_script, path_to_input], stdout=subprocess.PIPE) as script:
            output.write(script.stdout.read())

    with open("output.txt", "r") as output:
        lines = output.readlines()
        results = lines[-1].rstrip().split(" ")

    if os.path.exists("output.txt"):
        os.remove("output.txt")

        if args.debug:
            [print(l) for l in lines[:-1]]

    return (results[0], results[1])


def main(args: ap.Namespace) -> None:
    if args.day == -1:
        results = [run_day(x, args) for x in range(1, 13)]
        print("\n")
        [print(f"\tDay {x+1}\t->\tPart 1: {results[x][0]} | Part 2: {results[x][1]}")
         for x in range(0, 12)]
        print("\n")

    else:
        results = run_day(args.day, args)
        print(
            f"\n\tDay {args.day}\t->\tPart 1: {results[0]} | Part 2: {results[1]}\n")


if __name__ == "__main__":
    parser = ap.ArgumentParser()
    parser.add_argument("-d", "--day", type=int, default=-
                        1, help="Which day's code to run")
    parser.add_argument("-D", "--debug", action='store_true',
                        help="Enables verbose output")
    parser.add_argument("-t", "--test-input",
                        action='store_true', help="Use test input")
    args = parser.parse_args()

    main(args)
