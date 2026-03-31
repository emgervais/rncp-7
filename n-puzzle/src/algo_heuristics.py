import numpy as np
from src.utils import find_pos

def find_heuristic(heuristic):
    h = {"manhattan": manhattan, "manhattan_linear": linear_conflict, "euclidean": euclidean}
    return h[heuristic]
        
def manhattan(state, goal):
    value = 0
    for i, row in enumerate(state):
        for j, num in enumerate(row):
            x1, y1 = i, j
            x2, y2 = find_pos(num, goal)
            value += abs(x1 - x2) + abs(y1 - y2)
    return value

def euclidean(state, goal):
    value = 0
    for i, row in enumerate(state):
        for j, num in enumerate(row):
            x1, y1 = i, j
            x2, y2 = find_pos(num, goal)
            value += ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
    return round(value, 0)

def linear_conflict(state, goal):
    value = manhattan(state, goal)
    m = np.array([np.array(row) for row in state])

    for i, row in enumerate(m):
        value += check_conflicts(row, i, goal, True) * 2

    for j, col in enumerate(m.T):
        value += check_conflicts(col, j, goal, False) * 2

    return value

def check_conflicts(line, index, goal, is_row):
    conflicts = 0
    for t1 in range(len(line)):
        if line[t1] == 0:
            continue
        x, y = find_pos(line[t1], goal)
        
        if (is_row and x != index) or (not is_row and y != index):
            continue

        for t2 in range(t1 + 1, len(line)):
            if line[t2] == 0:
                continue
            x2, y2 = find_pos(line[t2], goal)

            if ((is_row and x2 == index and y > y2) or 
                (not is_row and y2 == index and x > x2)):
                conflicts += 1

    return conflicts