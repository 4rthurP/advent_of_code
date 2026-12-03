from .commons import AOC2026Day3  # ty: ignore[import-not-found]


class AOC2026Day3Part1(AOC2026Day3):
    verbose_output = True
    answer = 312
    example_answer = 30
    
    empty_space_char = "."
    tree_space_char = "#"

    def has_square(self, x: int, y: int, size: int, input: list[str]) -> bool:
        # Calc the position of the three other corners of the square of size 'size'
        line_a = input[y]
        line_b = input[y + size]
        pos = [
            line_a[x + size],
            line_b[x],
            line_b[x + size],
        ]

        # Return true if every of the three cornes contain a three
        return sum([1 if p == self.tree_space_char else 0 for p in pos]) == 3

    def solve(self):
        tree_count = 0
        lines = self.input.split("\n")
        y_max = len(lines)
        x_max = len(lines[0])

        for y in range(len(lines) - 1):
            line = lines[y]
            for x, char in enumerate(line):
                # Ignore if the first squre is itself empty of tree
                if char == self.empty_space_char:
                    continue
                
                # No need to check further then the closest wall on the right and bottom
                smallest_side = min(
                    y_max - y,
                    x_max - x
                )
                
                # Check every space starting from the one next to it
                found_squares = [
                    1 if self.has_square(x, y, size, lines) else 0
                    # Read each remaining char on the right of the line, starting on the next one
                    for size in range(1, smallest_side)
                ]
                tree_count += sum(found_squares)

        return tree_count
