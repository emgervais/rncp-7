from vector import Vector

#3d vector drawn perpendicular to two other vectors
print("--------test for cross product---------")

print("cross product of [0., 0., 1.] and [1., 0., 0.]")
u = Vector([0., 0., 1.])
v = Vector([1., 0., 0.])
print(Vector.cross_product(u, v))
# [0.]
# [1.]
# [0.]

print("cross product of [1., 2., 3.] and [4., 5., 6.]")
u = Vector([1., 2., 3.])
v = Vector([4., 5., 6.])
print(Vector.cross_product(u, v))
# [-3.]
# [6.]
# [-3.]

print("cross product of [4., 2., -3.] and [-2., -5., 16.]")
u = Vector([4., 2., -3.])
v = Vector([-2., -5., 16.])
print(Vector.cross_product(u, v))
# [17.]
# [-58.]
# [-16.]