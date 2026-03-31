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

    def row_echelon(self) -> 'Matrix':
        matrix = self.matrix
        for i in range(len(matrix)):
            if matrix[i][i] == 0:
                for j in range(i + 1, len(matrix)):
                    if matrix[j][i] != 0:
                        matrix[i], matrix[j] = matrix[j], matrix[i]
                        break
            if matrix[i][i] == 0:
                continue
            matrix[i] = [j / matrix[i][i] for j in matrix[i]]
            for j in range(len(matrix)):
                if j != i:
                    matrix[j] = [matrix[j][k] - matrix[i][k] * matrix[j][i] for k in range(len(matrix[j]))]
        return Matrix(matrix)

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
    
    @staticmethod
    def lerp(m1: 'Matrix', m2: 'Matrix', t: float | int) -> 'Matrix':
        if m1.shape() != m2.shape():
            return "Invalid matrix size"
        def calculate_lerp(m1, m2, t):
            return [i + (j - i) * t for i, j in zip(m1, m2)]
        return Matrix([calculate_lerp(u, v, t) for u, v in zip(m1.matrix, m2.matrix)])
