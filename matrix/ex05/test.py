from vector import Vector

#coreallated = 1 (0) not corelated = 0 (90) anticorelated = -1 (180)
print("--------test for angle cosine---------")

print("angle cosine of [1., 0.] and [1., 0.]")
u = Vector([1., 0.])
v = Vector([1., 0.])
print(Vector.angle_cos(u, v))
# 1.0

print("angle cosine of [1., 0.] and [0., 1.]")
u = Vector([1., 0.])
v = Vector([0., 1.])
print(Vector.angle_cos(u, v))
# 0.0

print("angle cosine of [-1., 1.] and [1., -1.]")
u = Vector([-1., 1.])
v = Vector([1., -1.])
print(Vector.angle_cos(u, v))
# -1.0

print("angle cosine of [2., 1.] and [4., 2.]")
u = Vector([2., 1.])
v = Vector([4., 2.])
print(Vector.angle_cos(u, v))
# 1.0

print("angle cosine of [1., 2., 3.] and [4., 5., 6.]")
u = Vector([1., 2., 3.])
v = Vector([4., 5., 6.])
print(Vector.angle_cos(u, v))
# 0.974631846