import math
from src.utils import find_pos
import time

def display_map(map: list[list[int]], title: str = "Map") -> None:
    size = len(map)
    padding = math.ceil(math.log10(size * size - 1))

    print(f"{title}")
    for row in map:
        for num in row:
            print(f"{num:{padding}} ", end="")
        print()
    print()

def play(start, moves):
    x, y = find_pos(0, start)
    state = [list(row) for row in start]
    for i, move in enumerate(moves):
        dx, dy = move
        state[x][y], state[dx][dy] = state[dx][dy], state[x][y]
        x, y = dx, dy
        display_map(state, f"After move: {i + 1}")

def log_results(result, t):
    visited, numStates, moves = result
    print(f"Visited states: {visited}")
    print(f"Total states: {numStates}")
    print(f"Moves: {moves}")
    print(f"Duration: {time.time() - t:.02f}")