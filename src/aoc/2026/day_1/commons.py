from aoc.core.puzzle import AOCPuzzle


class AOC2026Day1(AOCPuzzle):
    def parse_input(self):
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
        
        return found_ids, count_ids

    def find_ids_from_counts(self, top_counts: list[int], found_ids: list[int], count_ids: list[int]) -> list[int]:
        ### 
        # This method assumes that to make the puzzle solvable, top 4 count (and bellow) is not equal to any other count in the top 3
        # It does, however, handle the top 3 counts (or 2 of them) being the same by testing 'not found_ids[i] in top_ids'
        top_ids = []
        for t in top_counts:
            for i, c in enumerate(count_ids):
                if c == t and not found_ids[i] in top_ids:
                    top_ids.append(found_ids[i])
                    break
        
        return top_ids