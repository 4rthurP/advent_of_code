from .commons import AOC2026Day4  # ty: ignore[import-not-found]


class AOC2026Day4Part2(AOC2026Day4):
    verbose_output = True
    answer = 1605
    example_answer = 16


    def solve(self):
        barcode, n_distinct_colors = self.clean_barcode(self.input)
        return self.instructions_billed(barcode, n_distinct_colors)
