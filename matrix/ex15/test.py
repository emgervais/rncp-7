from matrix import Matrix
from vector import Vector

print("--------test for vector addition---------")
u = Vector([1 + 2j, 3 - 4j, 5])
v = Vector([2, -1j, 4 + 3j])

result = u + v
print(result)

u = Vector([1 + 2j, 3 - 4j, 5])
v = Vector([2, -1j, 4 + 3j])

result = u - v
print(result)