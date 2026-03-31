from vector import Vector   

class Matrix:
    def __init__(self, matrix: list):
        self.matrix = [v.vector for v in matrix] if isinstance(matrix[0], Vector) else matrix

    def shape(self) -> tuple:
        m = self.matrix
        shape = []
        while isinstance(m, list):
            shape.append(len(m))
            m = m[0]
        return tuple(shape)

    def is_square(self) -> bool:
        if not isinstance(self.matrix, list):
            return False
        return all(len(i) == len(self.matrix[0]) for i in self.matrix)

    def to_vector(self) -> Vector:
        return Vector([i for i in self.matrix for i in i])
    
    def __add__(self, m2: 'Matrix') -> 'Matrix':
        if self.shape() != m2.shape():
            return "Invalid matrix size"
        new_matrix = []
        for row1, row2 in zip(self.matrix, m2.matrix):
            r = [i + j for i, j in zip(row1, row2)]
            new_matrix.append(r)
        return Matrix(new_matrix)
    
    def __sub__(self, m2: 'Matrix') -> 'Matrix':
        if self.shape() != m2.shape():
            return "Invalid matrix size"
        new_matrix = []
        for row1, row2 in zip(self.matrix, m2.matrix):
            r = [i - j for i, j in zip(row1, row2)]
            new_matrix.append(r)
        return Matrix(new_matrix)
    
    def __mul__(self, s: int | float) -> 'Matrix':
        return Matrix([i * s for i in self.matrix])
    
    def __str__(self):
        return '\n'.join([str(i) for i in self.matrix])
    
    def mul_vec(self, v: Vector) -> Vector:
        if self.shape()[0] != v.size():
            return "Invalid matrix or vector size"
        return Vector([Vector(row).dot(v) for row in self.matrix])

    def mul_mat(self, m2: 'Matrix') -> 'Matrix':
        if self.shape() != m2.shape():
            return "Invalid matrix size"
        result = []
        for row in self.matrix:
            new_row = [Vector(row).dot(Vector(col)) for col in zip(*m2.matrix)]
            result.append(new_row)
        return Matrix(result)
    def trace(self) -> int | float:
        if not self.is_square():
            return "Invalid matrix"
        result = 0
        for i in range(len(self.matrix)):
            result += self.matrix[i][i]
        return result

    def transpose(self) -> 'Matrix':
        return Matrix([list(i) for i in zip(*self.matrix)])

    @staticmethod
    def lerp(m1: 'Matrix', m2: 'Matrix', t: float | int) -> 'Matrix':
        if m1.shape() != m2.shape():
            return "Invalid matrix size"
        def calculate_lerp(m1, m2, t):
            return [i + (j - i) * t for i, j in zip(m1, m2)]
        return Matrix([calculate_lerp(u, v, t) for u, v in zip(m1.matrix, m2.matrix)])
    