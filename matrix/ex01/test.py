from vector import Vector

#linear combination of vectors is helpful to describe vector amplitude and direction
print("--------test for Vector linear combination---------")
print("linear combination of v1[1, 2], v2[3, 4] and scaler [1, 2]")
print(Vector.linear_combination([Vector([1, 2]), Vector([3, 4])], [1, 2]))
print("linear combination of v1[1, 2, 3], v2[0, 10, -100] and scaler [10, -2]")
print(Vector.linear_combination([Vector([1, 2, 3]), Vector([0, 10, -100])], [10, -2]))
print("linear combination of v1[1, 0, 0], v2[0, 1, 0], v3[0, 0, 1] and scaler [10, -2, 0.5]")
print(Vector.linear_combination([Vector([1, 0, 0]), Vector([0, 1, 0]), Vector([0, 0, 1])], [10, -2, 0.5]))