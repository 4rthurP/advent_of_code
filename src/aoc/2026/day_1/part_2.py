import math

from .commons import AOC2026Day1  # ty: ignore[import-not-found]


class AOC2026Day1Part2(AOC2026Day1):
    verbose_output = True
    answer = 60294190
    example_answer = 193050

    def solve(self):
        found_ids, count_ids = self.parse_input() # Find and count the ids
        top_counts = sorted(count_ids)[:3] # Sort the count list in ascending order
        top_ids = self.find_ids_from_counts(top_counts, found_ids, count_ids) # Find the corresponding ids

        return math.prod(top_ids)

