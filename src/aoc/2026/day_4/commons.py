from aoc.core.puzzle import AOCPuzzle


class AOC2026Day4(AOCPuzzle):
    def clean_barcode(self, barcode: str) -> tuple[str, int]:
        barcode = barcode.replace("\n", "")
        colors = set(barcode)
        colors.discard("?")
        return barcode, len(colors)

    def instructions_billed(self, barcode: str, n_distinct_colors: int):
        # Answer is between the number of distinct colors and the total length of the barcode
        for n_instructions in range(n_distinct_colors, len(barcode) + 1):
            # Check that every position is coherent (has same char or a "?") if we use this number of instructions
            found_incoherence = False
            for pos in range(0, n_instructions):
                # Exit has soon as one error has been found 
                # (list comprehension would test every position even if the first one was not possible)
                if not self.check_position(barcode, pos, n_instructions):
                    found_incoherence = True
                    break

            # All positions match, we have found the minimal number of instructions
            if not found_incoherence:
                return n_instructions

        raise ValueError("This should not be possible")

    def check_position(self, barcode: str, start_position: int, distance: int) -> bool:
        color = barcode[start_position]
        position = start_position + distance
        while position < len(barcode):
            # If we started with a joker and we found a valid color, we use that as a reference from now on
            new_color = barcode[position]
            if color == "?" and new_color != "?":
                color = new_color

            # Color at this position neither the same as the reference color or a joker
            if new_color != color and new_color != "?":
                return False
            position += distance

        return True