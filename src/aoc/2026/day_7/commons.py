import re
from enum import StrEnum

from aoc.commons.grid import Coord
from aoc.core.puzzle import AOCPuzzle


class InstructionType(StrEnum):
    COORDS = "coords"
    BETWEEN = "between"
    FROM = "from"
    MIRROR = "mirror"

class LocationInstruction:
    name: str
    coords: Coord | None = None
    from_point: tuple[str, Coord] | None = None
    between_points: tuple[str, str] | None = None
    type: InstructionType

    def __init__(self, name: str):
        self.name = name

    @property
    def is_solved(self):
        return self.coords is not None

    def __repr__(self):
        repr = f"Instruction {self.name}"
        if self.is_solved:
            repr += f" located on {self.coords},"
        if self.type == InstructionType.FROM:
            repr += f" defined at {self.from_point[1]} from {self.from_point[0]}"  # ty: ignore[not-subscriptable]
        if self.type == InstructionType.BETWEEN:
            repr += f" defined between {self.between_points[0]} and {self.between_points[1]}"  # ty: ignore[not-subscriptable]
        if self.type == InstructionType.MIRROR:
            repr += f" defined outside {self.between_points[0]} and {self.between_points[1]}"  # ty: ignore[not-subscriptable]

        return repr

    def set(self, coords: Coord):
        self.coords = coords

    def define_at(self, x: str | int, y: str | int):
        self.coords = Coord(x=int(x), y=int(y))
        self.type = InstructionType.COORDS
        return self

    def define_from(self, reference: str, reference_x: str | int, reference_y: str | int):
        self.from_point = (reference, Coord(x=int(reference_x), y=int(reference_y)))
        self.type = InstructionType.FROM
        return self

    def define_between(self, reference_a: str, reference_b: str):
        self.between_points = (reference_a, reference_b)
        self.type = InstructionType.BETWEEN
        return self

    def define_mirror(self, reference_a: str, reference_b: str):
        self.between_points = (reference_a, reference_b)
        self.type = InstructionType.MIRROR
        return self

    def corrolaries(self) -> list[InstructionType]:
        if self.type == InstructionType.COORDS:
            return []
        if self.type == InstructionType.FROM:
            if self.from_point is None:
                raise ValueError
            return [LocationInstruction(self.depends_on[0]).define_from(self.name,-self.from_point[1].x, -self.from_point[1].y)]
        return [
            LocationInstruction(self.depends_on[0]).define_mirror(self.name, self.depends_on[1]),
            LocationInstruction(self.depends_on[1]).define_mirror(self.name, self.depends_on[0]),
        ]

    def solve(self, references: list[Coord]) -> Coord:
        if self.type == InstructionType.BETWEEN:
            self.coords = references[0].middle_point(references[1])
            return self.coords

        if self.type == InstructionType.MIRROR:
            self.coords = Coord(
                references[0].x + (references[1].x - references[0].x),
                references[0].y + (references[1].y - references[0].y),
            )
            return self.coords


        if self.type == InstructionType.COORDS or self.is_solved or self.from_point is None:
            raise ValueError

        self.coords = references[0].translate(self.from_point[1])
        return self.coords


    @property
    def depends_on(self) -> list[str]:
        if self.is_solved:
            return []
        if self.from_point is not None:
            return [self.from_point[0]]

        if self.between_points is not None:
            return [*self.between_points]

        raise ValueError

    def update_dependencies(self, old: str, new: str):
        if old not in self.depends_on:
            return
        if self.between_points is not None:
            if self.between_points[0] == old:
                self.between_points = (new, self.between_points[1])
            if self.between_points[1] == old:
                self.between_points = (self.between_points[0], new)
        if self.from_point is not None and self.from_point[0] == old:
            self.from_point = (new, self.from_point[1])


class AOC2026Day7(AOCPuzzle):
    
    
    def read_instructions(self):
        self.instruction_set = {}
        location_regex = "([A-Z]+)"
        coordinate_regex = "([-+]?[0-9]+)"

        for instruction in self.read_input():
            from_match = re.search(
                f"{location_regex} is {coordinate_regex},{coordinate_regex} from {location_regex}", instruction
            )
            between_match = re.search(
                f"{location_regex} is between {location_regex} and {location_regex}", instruction
            )
            coords_match = re.search(
                f"{location_regex} is at {coordinate_regex},{coordinate_regex}", instruction
            )
            if from_match is not None:
                instruction_name = from_match[1]
                instruction = LocationInstruction(
                    name=instruction_name
                ).define_from(
                    from_match[4],
                    from_match[2],
                    from_match[3],
                )
            elif between_match is not None:
                instruction_name = between_match[1]
                instruction = LocationInstruction(
                    instruction_name
                ).define_between(between_match[2],between_match[3])
            else:
                if coords_match is None:
                    raise ValueError
                instruction_name = coords_match[1]
                instruction = LocationInstruction(
                    instruction_name
                ).define_at(coords_match[2],coords_match[3])

            self.save_instruction_in_set(instruction_name, instruction)

    def save_instruction_in_set(self, instruction_name: str, instruction: LocationInstruction):
        pass