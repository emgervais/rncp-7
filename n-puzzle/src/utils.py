import random

def generate_spiral_goal(size: int) -> list[list[int]]:
    matrix = [[0] * size for _ in range(size)]
    top, bottom = 0, size - 1
    left, right = 0, size - 1
    number = 1
    target = size * size - 1

    while number <= target and top <= bottom and left <= right:
        for i in range(left, right + 1):
            if number <= target:
                matrix[top][i] = number
                number += 1
        top += 1

        for i in range(top, bottom + 1):
            if number <= target:
                matrix[i][right] = number
                number += 1
        right -= 1

        for i in range(right, left - 1, -1):
            if number <= target:
                matrix[bottom][i] = number
                number += 1
        bottom -= 1

        for i in range(bottom, top - 1, -1):
            if number <= target:
                matrix[i][left] = number
                number += 1
        left += 1

    if size % 2 == 1:
        zero_row = size // 2
        zero_col = size // 2
    else:
        zero_row = size // 2
        zero_col = size // 2 - 1

    matrix[zero_row][zero_col] = 0

    return tuple(tuple(row) for row in matrix)

def find_pos(target, state):
    for i, row in enumerate(state):
        for j, num in enumerate(row):
            if num == target:
                return i, j
    return -1, -1

def generate_map(size: int) -> list[list[int]]:
    map = [[-1] * size for _ in range(size)]
    amount = size * size
    all_numbers = list(range(amount))
    random.shuffle(all_numbers)
    for i in range(size):
        for j in range(size):
            map[i][j] = all_numbers.pop()

    if invalid(map):
        print("Invalid map, generating new map")
        return generate_map(size)
    return map

def invalid(map):
    size = len(map)
    snail = generate_spiral_goal(size)
    flat_map = [num for row in map for num in row]
    flat_snail = [num for row in snail for num in row]
    flat_snail.remove(0)
    pos_map = []
    for num in flat_map:
        if num == 0:
            continue
        pos_map.append(flat_snail.index(num))

    inversions = 0
    for i, num in enumerate(pos_map):
        for j in range(i + 1, len(pos_map)):
            if pos_map[j] < num:
                inversions += 1
    if size % 2 == 1:
        return inversions % 2 == 1
    else:
        zero_row = size - find_pos(0, map)[0] - 1
        if size % 4 == 0:
            return (zero_row % 2 == 0) == (inversions % 2 == 0)
        else:
            return not((zero_row % 2 == 0) == (inversions % 2 == 0))