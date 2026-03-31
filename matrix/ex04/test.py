from vector import Vector

# The L2 norm represents the "straight-line" distance in Euclidean space.
# The L1 norm measures the total length of the "path" traversed when moving between points.
# The L∞ norm captures the largest single "step" in any dimension.
print("--------test for norms vector---------")
print("norms of [0,0,0]")
print(Vector([0., 0., 0.]).norm_1())
print(Vector([0., 0., 0.]).norm())
print(Vector([0., 0., 0.]).norm_inf())
print("norms of [1., 2., 3.]")
print(Vector([1., 2., 3.]).norm_1())
print(Vector([1., 2., 3.]).norm())
print(Vector([1., 2., 3.]).norm_inf())
print("norms of [-1., -2.]")
print(Vector([-1., -2.]).norm_1())
print(Vector([-1., -2.]).norm())
print(Vector([-1., -2.]).norm_inf())