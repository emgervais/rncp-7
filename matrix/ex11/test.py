from matrix import Matrix

# Matrix row echelon form tests
print("--------test for matrix determinent---------")

print("determinent of [[ 1., -1.],[-1., 1.],]")
u = Matrix([
[ 1., -1.],
[-1., 1.],
])
print(u.determinant())
# [1.0, 0.0, 0.0]
# [0.0, 1.0, 0.0]
# [0.0, 0.0, 1.0]

print("determinent of [[2., 0., 0.],[0., 2., 0.],[0., 0., 2.],]")
u = Matrix([
[2., 0., 0.],
[0., 2., 0.],
[0., 0., 2.],
])
print(u.determinant())
# [1.0, 0.0]
# [0.0, 1.0]

print("determinent of [8., 5., -2.],[4., 7., 20.],[7., 6., 1.],]")
u = Matrix([
[8., 5., -2.],
[4., 7., 20.],
[7., 6., 1.],
])
print(u.determinant())
# [1.0, 2.0]
# [0.0, 0.0]

print("determinent of [[ 8., 5., -2., 4.],[ 4., 2.5, 20., 4.],[ 8., 5., 1., 4.],[28., -4., 17., 1.],]")
u = Matrix([
[ 8., 5., -2., 4.],
[ 4., 2.5, 20., 4.],
[ 8., 5., 1., 4.],
[28., -4., 17., 1.],
])
print(u.determinant())
# [1.0, 0.625, 0.0, 0.0, -12.1666667]
# [0.0, 0.0, 1.0, 0.0, -3.6666667]
# [0.0, 0.0, 0.0, 1.0, 29.5]