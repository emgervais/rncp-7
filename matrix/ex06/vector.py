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
        if isinstance(v2, (int, float)):
            return self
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

    def dot(self, v2):
        if self.size() != v2.size():
            return "Invalid vectors size"
        result = 0
        for i, j in zip(self.vector, v2.vector):
            result = math.fma(i, j, result)
        return result

    def norm(self):
        return self.dot(self) ** 0.5

    def norm_1(self):
        return sum([abs(i) for i in self.vector])

    def norm_inf(self):
        return max([abs(i) for i in self.vector])
    
    @staticmethod
    def angle_cos(v1, v2):
        if v1.size() != v2.size():
            return "Invalid vectors size"
        return v1.dot(v2) / (v1.norm() * v2.norm())

    @staticmethod
    def linear_combination(vectors: list, coefficients: list):
        if len(vectors) != len(coefficients):
            return "Invalid vectors size"
        
        result = 0
        for v, c in zip(vectors, coefficients):
            result = math.fma(v, c, result)
        
        return result
    
    @staticmethod
    def lerp(u, v, t):
        if not u.size() == v.size():
            return "Invalid vectors size"
        if not isinstance(u, Vector) or not isinstance(v, Vector) or not isinstance(t, (int, float)):
            return "Invalid params"
        
        result = []
        for u_i, v_i in zip(u.vector, v.vector):
            result.append(math.fma(t, v_i - u_i, u_i))
        
        return Vector(result)
    
    @staticmethod
    def cross_product(u, v):
        if not u.size() == v.size() == 3:
            return "Invalid vectors size"
        if not isinstance(u, Vector) or not isinstance(v, Vector):
            return "Invalid params"
        
        result = [
            u.vector[1] * v.vector[2] - u.vector[2] * v.vector[1],
            u.vector[2] * v.vector[0] - u.vector[0] * v.vector[2],
            u.vector[0] * v.vector[1] - u.vector[1] * v.vector[0]
        ]
        
        return Vector(result)