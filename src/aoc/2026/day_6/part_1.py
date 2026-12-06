from .commons import AOC2026Day6  # ty: ignore[import-not-found]


class AOC2026Day6Part1(AOC2026Day6):
    verbose_output = True
    answer = 1252
    example_answer = 6

    def solve(self):
        airfield = self.generate_airfield_hologram()

        # Starting from top left corner, fill every empty cells with two neighbors, advance diagonally until hitting the middle piece
        for i in range(1, airfield.size - 1):
            for coords in airfield.walk_corners(i):
                airfield.solve_cell(coords, self.manual)

        # We stopped just before solving the center cell
        # because it's the only lamp we need to solve at this distance and we know it's precise coordinates
        center = airfield.solve_cell(
            (airfield.center, airfield.center),
            self.manual,
        )

        return int(center)
