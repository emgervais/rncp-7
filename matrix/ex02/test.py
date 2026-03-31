from vector import Vector
from matrix import Matrix

#linear interpolation between two vectors is helpful for transition or creating new data points(in between the two vector and matrixes)
print("--------test for lerp vector---------")
print("calculate linear combination of v1[1, 2, 3], v2[4, 5, 6] and coeficients [0.5, 0.5]")
print(Vector.lerp(Vector([21]), Vector([42]), 0.3))
print("calculate lerp of v1[2, 1], v2[4, 2] and scaler 0.3")
print(Vector.lerp(Vector([2, 1]), Vector([4, 2]), 0.3))
print("calculate lerp of v1[1, 0, 0], v2[0, 1, 0] and scaler 1")
print(Vector.lerp(Vector([1, 0, 0]), Vector([0, 1, 0]), 1))
print("calculate linear interpolation between two matrix[[2 , 1], [3, 4]] and [[20 , 10], [30, 40]] with t = 0.5")
print(Matrix.lerp(Matrix([[2 , 1], [3, 4]]), Matrix([[20 , 10], [30, 40]]), 0.5))