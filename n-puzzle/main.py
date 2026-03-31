import argparse
from src.parse import open_parse
import time
from src.algo import algo
from src.utils import generate_map
from src.logs import log_results, display_map

def main():
    parser = argparse.ArgumentParser(description="Solve 15 puzzle")
    parser.add_argument("--algo", type=str, choices=["ida", "a", "both"], default="a", help="Algorithm to use")
    parser.add_argument("--heuristic", type=int, choices=[1, 2, 3], help="Heuristic to use: 1 - Manhattan, 2 - Manhattan Linear, 3 - Euclidean", default=2)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", "--path", type=str, help="Path to puzzle file")
    group.add_argument("--size", type=int, choices=range(3, 101), help="Generate random puzzle of given size")
    args = parser.parse_args()

    if args.file:
        map = open_parse(args.file)
    else:
        map = generate_map(args.size)

    heuristic_map = ["manhattan", "manhattan_linear", "euclidean"]
    heuristic = heuristic_map[args.heuristic - 1]
    display_map(map, "Initial state:")

    if args.algo == "ida" or args.algo == "both":
        t = time.time()
        algo_class = algo(map, heuristic)
        result = algo_class.solve_ida()
        log_results(result, t)
    if args.algo == "a" or args.algo == "both":
        t = time.time()
        algo_class = algo(map, heuristic)
        result = algo_class.solve_a()
        log_results(result, t)
    

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Interrupted")
        exit(0)
