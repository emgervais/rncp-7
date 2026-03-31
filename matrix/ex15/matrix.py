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

    def rref(self):
        M = self.matrix
        rows, cols = len(M), len(M[0])
        piv_row, piv_col = 0, 0

        while piv_row < rows and piv_col < cols:
            pivot_offset = None
            for i in range(piv_row, rows):
                if not M[i][piv_col] == 0:
                    pivot_offset = i - piv_row
                    break

            if pivot_offset is None:
                piv_col += 1
                continue

            if pivot_offset != 0:
                M[piv_row], M[piv_row + pivot_offset] = M[piv_row + pivot_offset], M[piv_row]

            pivot_val = M[piv_row][piv_col]
            if not pivot_val == 0:
                M[piv_row] = [x / pivot_val for x in M[piv_row]]

            for i in range(rows):
                if i != piv_row and not M[i][piv_col] == 0:
                    factor = M[i][piv_col]
                    M[i] = [x - factor * M[piv_row][j] for j, x in enumerate(M[i])]

            piv_row += 1
            piv_col += 1

        return Matrix(M)

    def determinant(self):
        def upper_triangle(matrix):
            M = [row[:] for row in matrix]
            rows, cols = len(M), len(M[0])
            sign = 1
            for i in range(rows):
                if M[i][i] == 0:
                    for j in range(i+1, rows):
                        if M[j][i] != 0:
                            M[i], M[j] = M[j], M[i]
                            sign *= -1
                            break
                    else:
                        return M, sign

                for j in range(i+1, rows):
                    ratio = M[j][i] / M[i][i]
                    M[j] = [M[j][k] - ratio * M[i][k] for k in range(cols)]

            return M, sign

        if not self.is_square() or self.shape()[0] > 4:
            return "Invalid matrix"
        if self.shape() == (2, 2):
            return self.matrix[0][0] * self.matrix[1][1] - self.matrix[0][1] * self.matrix[1][0]
        
        upper_triangular, sign = upper_triangle(self.matrix)
        det = sign
        for i in range(len(upper_triangular)):
            det *= upper_triangular[i][i]
        return det

    def inverse(self):
        if not self.is_square():
            return "Invalid matrix"
        if self.determinant() == 0:
            return "Matrix is not invertible"

        I = [[1 if i == j else 0 for j in range(len(self.matrix))] for i in range(len(self.matrix))]
        augmented_matrix = [row + I[i] for i, row in enumerate(self.matrix)]
        rref_matrix = Matrix(augmented_matrix).rref().matrix
        return Matrix([row[len(self.matrix):] for row in rref_matrix])

    def rank(self)->int:
        return len([row for row in self.rref().matrix if any(row)])
    @staticmethod
    def lerp(m1: 'Matrix', m2: 'Matrix', t: float | int) -> 'Matrix':
        if m1.shape() != m2.shape():
            return "Invalid matrix size"
        def calculate_lerp(m1, m2, t):
            return [i + (j - i) * t for i, j in zip(m1, m2)]
        return Matrix([calculate_lerp(u, v, t) for u, v in zip(m1.matrix, m2.matrix)])
