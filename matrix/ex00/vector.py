import math

class Vector:
    def __init__(self, vector: list):
        self.vector = vector

    def size(self):
        return len(self.vector)

    def to_matrix(self):
        side = int(self.size() ** 0.5)
        if side ** 2 != self.size():
            return "Invalid vector"
        matrix = []
        for i in range(0, len(self.vector), side):
            matrix.append(self.vector[i:i + side])
        return matrix
    
    def __add__(self, v2):
        if self.size() != v2.size():
            return "Invalid vectors size"
        return Vector([i + j for i, j in zip(self.vector, v2.vector)])
    
    def __sub__(self, v2):
        if self.size() != self.size():
            return "Invalid vectors size"
        return Vector([i - j for i, j in zip(self.vector, v2.vector)])
    
    def __mul__(self, s):
        if isinstance(s, (int, float)):
            return Vector([i * s for i in self.vector])
        return NotImplemented
    
    def __str__(self):
        return str(self.vector)
            