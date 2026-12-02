import math

from .commons import AOC2026Day1  # ty: ignore[import-not-found]


class AOC2026Day1Part1(AOC2026Day1):
    verbose_output = True
    answer = 16309368
    example_answer = 186276

    def solve(self):
        found_ids = []
        count_ids = []

        # Count all IDs
        for line in self.read_input():
            id = int(line)
            try:
                # Already in the list
                p = found_ids.index(id)
                count_ids[p] += 1
                continue
            except ValueError:
                # Append the new id
                found_ids.append(id)
                count_ids.append(1)

        ###
        # The next part assumes that to make the puzzle solvable, top 4 count (and bellow) is not equal to any other count in the top 3
        # It does, however, handle the top 3 counts (or 2 of them) being the same by testing 'not found_ids[i] in top_ids'

        # Sort the count list
        top_counts = sorted(count_ids, reverse=True)[:3]

        # Find the corresponding ids
        top_ids = []
        for t in top_counts:
            for i, c in enumerate(count_ids):
                if c == t and not found_ids[i] in top_ids:
                    top_ids.append(found_ids[i])
                    break

        self.log(top_ids)

        return math.prod(top_ids)
