from vector import Vector

#single point for two vectors is helpful to find the angle between them
print("--------test for dot product vector---------")
print("dot product of [0, 0] and [1, 1]")
print(Vector([0, 0]).dot(Vector([1, 1])))
print("dot product of [1, 1] and [1, 1]")
print(Vector([1, 1]).dot(Vector([1, 1])))
print("dot product of [-1, 6] and [3, 2]")
print(Vector([-1, 6]).dot(Vector([3, 2])))