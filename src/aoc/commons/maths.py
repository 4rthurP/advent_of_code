from multiprocessing import Value
from math import sqrt
import math


def is_almost_integral(value: float, tolerance: float = 0.01):
    """Check if value is within tolerance of the nearest integer"""
    nearest_integral = round(value)
    return math.isclose(value, nearest_integral, abs_tol=tolerance)

class Equation:
    solutions: list[int | float]
    degree: int = 0

    def __repr__(self):
        return "An undefined equation."
    @property
    def is_solvable(self):
        return True

    def solve(self):
        if not self.is_solvable:
            raise ValueError(f"Unsolvable expression: {self}")

        pass

    def _set_solutions(self, solutions: list[int | float]) -> list[int | float]:
        if len(solutions) != self.degree:
            raise ValueError("Incorrect number of solutions found")
        solutions.sort()
        self.solution= solutions

        return solutions


class FirstDegreeEquation(Equation):
    a: int | float
    b: int | float
    degree: int = 1

    def __init__(self, a: int | float = 0, b: int | float = 0):
        self.a =a
        self.b = b

    def __repr__(self):
        return f"First degree equation: {self.a}x + {self.b}"

    def solve(self) -> list[int | float]:
        super().solve()

        solution = - self.b / self.a
        return self._set_solutions([solution])

class SecondDegreeEquation(Equation):
    a: int | float
    b: int | float
    c: int | float

    discriminant: int | float
    degree: int = 2

    def __init__(self, a: int | float = 0, b: int | float = 0, c: int | float = 0):
        self.a =a
        self.b = b
        self.c = c

        self.discriminant = (self.b * self.b) - (4 * self.a * self.c)
    
    @property
    def is_solvable(self):
        return self.discriminant >= 0

    def __repr__(self):
        return f"Second degree equation: {self.a}x² + {self.b}x + {self.c}"

    def solve(self) -> list[int | float]:
        super().solve()

        if self.discriminant == 0:
            solutions = [
                - self.b / (2 * self.a)
            ]
        else:
            solutions = [
                (-self.b - sqrt(self.discriminant))/(2 * self.a),
                (-self.b + sqrt(self.discriminant))/(2 * self.a)
            ]

        return self._set_solutions(solutions)

    