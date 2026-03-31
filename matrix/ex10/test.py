from matrix import Matrix

# Matrix row echelon form tests
print("--------test for matrix row echelon form---------")

print("row echelon form of [[1., 0., 0.],[0., 1., 0.],[0., 0., 1.],]")
u = Matrix([
[1., 0., 0.],
[0., 1., 0.],
[0., 0., 1.],
])
print(u.rref())
# [1.0, 0.0, 0.0]
# [0.0, 1.0, 0.0]
# [0.0, 0.0, 1.0]

print("row echelon form of [[1., 2.],[3., 4.],]")
u = Matrix([
[1., 2.],
[3., 4.],
])
print(u.rref())
# [1.0, 0.0]
# [0.0, 1.0]

print("row echelon form of [[1., 2.],[2., 4.],]")
u = Matrix([
[1., 2.],
[2., 4.],
])
print(u.rref())
# [1.0, 2.0]
# [0.0, 0.0]

print("row echelon form of [[8., 5., -2., 4., 28.],[4., 2.5, 20., 4., -4.],[8., 5., 1., 4., 17.],]")
u = Matrix([
[8., 5., -2., 4., 28.],
[4., 2.5, 20., 4., -4.],
[8., 5., 1., 4., 17.],
])
print(u.rref())
# [1.0, 0.625, 0.0, 0.0, -12.1666667]
# [0.0, 0.0, 1.0, 0.0, -3.6666667]
# [0.0, 0.0, 0.0, 1.0, 29.5]