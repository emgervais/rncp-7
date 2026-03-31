from matrix import Matrix
from math import tan
import numpy as np

def projection(fov: float, ratio: float, near: float, far: float) -> Matrix:
    fov = fov * np.pi / 180
    f = 1 / tan(fov / 2)
    near_min_far = near - far
    top = near * f
    bottom = -top
    return Matrix([
        [f / ratio, 0, 0, 0],
        [0, f, (top + bottom) / (top - bottom), 0],
        [0, 0, (near + far) / near_min_far, (2 * near * far) / near_min_far],
        [0, 0, -1, 0]
    ]).transpose()

for row in projection(90, 1, 0.00001, 50).matrix:
    for i, element in enumerate(row):
        if i == len(row) - 1:
            print(element, end='\n')
        else:
            print(element, end=', ')