class Matrix:
    def __init__(self, matrix):
        self.matrix = matrix

    def shape(self):
        m = self.matrix
        shape = []
        while isinstance(m, list):
            shape.append(len(m))
            m = m[0]
        return tuple(shape)

    def is_square(self):
        if not isinstance(self.matrix, list):
            return False
        return all(len(i) == len(self.matrix[0]) for i in self.matrix)

    def to_vector(self):
        return [i for i in self.matrix for i in i]
    
    def __add__(self, m2):
        if self.shape() != m2.shape():
            return "Invalid matrix size"
        new_matrix = []
        for row1, row2 in zip(self.matrix, m2.matrix):
            r = [i + j for i, j in zip(row1, row2)]
            new_matrix.append(r)
        return Matrix(new_matrix)
    
    def __sub__(self, m2):
        if self.shape() != m2.shape():
            return "Invalid matrix size"
        new_matrix = []
        for row1, row2 in zip(self.matrix, m2.matrix):
            r = [i - j for i, j in zip(row1, row2)]
            new_matrix.append(r)
        return Matrix(new_matrix)
    
    def __mul__(self, s):
        if isinstance(s, (int, float)):
            return Matrix([i * s for i in self.matrix])
        return NotImplemented
    
    def __str__(self):
        return str(self.matrix)
    
    def lerp(m1, m2, t):
        if not isinstance(m1, Matrix) or not isinstance(m2, Matrix) or not isinstance(t, (int, float)):
            return "Invalid params"
        if m1.shape() != m2.shape():
            return "Invalid matrix size"
        def calculate_lerp(m1, m2, t):
            return [i + (j - i) * t for i, j in zip(m1, m2)]
        return Matrix([calculate_lerp(u, v, t) for u, v in zip(m1.matrix, m2.matrix)])