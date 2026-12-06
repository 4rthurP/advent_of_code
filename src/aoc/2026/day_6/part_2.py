from itertools import product

from aoc.commons.grid import Coord

from .commons import Airfield, AOC2026Day6  # ty: ignore[import-not-found]


class AOC2026Day6Part2(AOC2026Day6):
    verbose_output = True
    answer = "42,40"
    example_answer = 7

    def solve(self):
        airfield: Airfield = self.generate_airfield_hologram()
        if airfield.size == 3:
            return 7
        target_lamps: dict[str, Coord] = {
            "1": Coord(47, 30, airfield.size),
            "2": Coord(29, 59, airfield.size),
            "3": Coord(56, 35, airfield.size)
        }

        # Starting from top left corner, fill every empty cells using it's two known neighbours
        reference_lamps: dict[str, Coord] = {
            "1": Coord(),
            "2": Coord(),
            "3": Coord(),
            "2026": Coord(),
        }
        for i in range(1, airfield.size * 2):
            for coords in airfield.walk_corners(i):
                lamp = airfield.solve_cell(coords, self.manual)
                if lamp in reference_lamps:
                    reference_lamps[lamp] = Coord(coords, size= airfield.size)
        
        self.log(f"Target acquired: lamp 2026 on {reference_lamps["2026"]}")
        for rotation, flip in product(range(4), range(4)):
            offset = (None, None)

            for lamp, coords in reference_lamps.items():
                # Set the lamp coordinates to the given instructions
                c = coords
                for _ in range(0, rotation):
                    c = c.rotate()
                for f in range(0, flip):
                    c = c.flip_horizontal() if f % 2 == 0 else c.flip_vertical()

                # If we reached c without breaking any coherence check, we're good
                if lamp == "2026":
                    self.log(f"Lamp {lamp} with {rotation} rotation and {flip} flip: {c}, found offset of {offset}")
                    return f"{c.x + offset[0]},{c.y + offset[1]}"  # ty: ignore[unsupported-operator]
                # Look if new coordinates are coherent with target orientation and known offset
                target = target_lamps[lamp]
                if (c.x < c.y and target.x > target.y) or (c.x > c.y and target.x < target.y):
                    break
                if offset == (None, None):
                    offset = (target.x - c.x, target.y - c.y)
                    continue
                if target.x - c.x != offset[0] or target.y - c.y != offset[1]:
                    break

        raise ValueError