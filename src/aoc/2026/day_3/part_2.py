from .commons import AOC2026Day3  # ty: ignore[import-not-found]


class Coord:
    x: int
    y: int

    def __init__(self, y: int, x: int):
        self.x = x
        self.y = y

    def is_outside(self, y_max: int, x_max: int) -> bool:
        return self.x < 0 or self.y < 0 or self.x >= x_max or self.y >= y_max

    def __repr__(self):
        return f"[{self.y};{self.x}]"

class AOC2026Day3Part2(AOC2026Day3):
    verbose_output = True
    answer = 1417
    example_answer = 6
    
    empty_space_char = "."
    tree_space_char = "#"
    lines: list[str]

    def list_possible_squares(self, x: int, y: int, max_size: int) -> int:
        squares_found = 0
        for dist in range(1, self.x_max - x):
            # Try every rotation, stopping at max_distance (90°)
            for rotation in range(x+1):
                squares_found += self.has_square(x, y, dist, rotation)

        return squares_found


    def has_square(self, x: int, y: int, size: int, rotation: int = 0) -> int:
        coords = [
            Coord(y+rotation, x+size),
            Coord(y+size+rotation, x+size-rotation),
            Coord(y+size, x-rotation),
        ]

        for c in coords:
            if c.is_outside(self.y_max, self.x_max):
                return 0

            if self.lines[c.y][c.x] == self.empty_space_char:
                return 0

        return 1

    @property
    def y_max(self)->int:
        return len(self.lines)

    @property
    def x_max(self)->int:
        return len(self.lines[0])

    def solve(self):
        self.lines = self.input.split("\n")
        tree_count = 0
        y_max = self.y_max
        x_max = self.x_max

        for y in range(len(self.lines) - 1):
            line = self.lines[y]
            for x, char in enumerate(line):
                if char == self.empty_space_char:
                    continue

                tree_count += self.list_possible_squares(x, y, min(
                    y_max - y,
                    x_max - x
                ))

        return tree_count

