from matrix import Matrix

print("--------test for matrix transpose---------")

print("transpose of [[1., 1.], [0., 1.]]")
u = Matrix([[1., 1.], [0., 1.]])
print(u.transpose())
# 2.0

print("transpose of [[2., -5., 0.], [4., 3., 7.], [-2., 3., 4.]]")
u = Matrix([[2., -5., 0.], [4., 3., 7.], [-2., 3., 4.]])
print(u.transpose())
# 9.0

print("transpose of [[-2., -8.], [1., -23.], [0., 6.]]")
u = Matrix([[-2., -8.], [1., -23.], [0., 6.]])
print(u.transpose())
# -21.0