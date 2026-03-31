from matrix import Matrix

# Matrix row echelon form tests
print("--------test for matrix rank---------")

print("rank of [[1., 0., 0.],[0., 1., 0.],[0., 0., 1.],]")
u = Matrix([
[1., 0., 0.],
[0., 1., 0.],
[0., 0., 1.],
])
print(u.rank())


print("rank of [[ 1., 2., 0., 0.],[ 2., 4., 0., 0.],[-1., 2., 1., 1.],]")
u = Matrix([
[ 1., 2., 0., 0.],
[ 2., 4., 0., 0.],
[-1., 2., 1., 1.],
])
print(u.rank())

print("rank of [[ 8., 5., -2.],[ 4., 7., 20.],[ 7., 6., 1.],[21., 18., 7.],]")
u = Matrix([
[ 8., 5., -2.],
[ 4., 7., 20.],
[ 7., 6., 1.],
[21., 18., 7.],
])
print(u.rank())

print("rank of [[ 1., 2., 4.],[ 2., 4., 8.],[ 3., 6., 12.],]")
u = Matrix([
[ 1., 2., 4.],
[ 2., 4., 8.],
[ 3., 6., 12.],
])
print(u.rank())
