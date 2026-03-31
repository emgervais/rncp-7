from matrix import Matrix

# In quantum mechanics, the trace of a density matrix represents probabilities.
# In statistics, the trace of the covariance matrix is the total variance of a multivariate random variable.
# Regularization techniques often involve the trace (e.g., trace norm minimization).
# The trace of a matrix is the sum of its diagonal elements.
print("--------test for matrix trace---------")

print("trace of [[1., 0.], [0., 1.]]")
u = Matrix([[1., 0.], [0., 1.]])
print(u.trace())
# 2.0

print("trace of [[2., -5., 0.], [4., 3., 7.], [-2., 3., 4.]]")
u = Matrix([[2., -5., 0.], [4., 3., 7.], [-2., 3., 4.]])
print(u.trace())
# 9.0

print("trace of [[-2., -8., 4.], [1., -23., 4.], [0., 6., 4.]]")
u = Matrix([[-2., -8., 4.], [1., -23., 4.], [0., 6., 4.]])
print(u.trace())
# -21.0