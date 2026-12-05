from .commons import AOC2026Day4  # ty: ignore[import-not-found]


class AOC2026Day4Part1(AOC2026Day4):
    verbose_output = True
    answer = 8029
    example_answer = 16

    def solve(self):
        total_instructions = 0
        for barcode in self.read_input():
            ## Setup: Find the number of valid colors in the barcode
            barcode, n_distinct_colors = self.clean_barcode(barcode)
    
            ## Easy edge cases
            # Bar code as one or no color, 1 instruction needed
            if n_distinct_colors <= 1:
                total_instructions += 1
                continue
            # Barcode only consists of distinct colors
            if n_distinct_colors == len(barcode):
                total_instructions += len(barcode)
                continue

            total_instructions += self.instructions_billed(barcode, n_distinct_colors)

        return total_instructions