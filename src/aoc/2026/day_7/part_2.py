
from typing import TYPE_CHECKING

from .commons import (  # ty: ignore[import-not-found]
    AOC2026Day7,
    InstructionType,
    LocationInstruction,
)

# import sys
# sys.setrecursionlimit(50_000)
if TYPE_CHECKING:
    from aoc.commons.grid import Coord


class AOC2026Day7Part2(AOC2026Day7):
    verbose_output = True
    # answer = 0
    skip_example = True
    skip_puzzle = True

    instruction_set: dict[str, list[LocationInstruction]]
    solved_coords: dict[str, Coord]

    def solve(self):
        # Directions for future Arthru
        # Solve all points easily solvable (maybe skip outside points for now, might have an issue)
        # Build a tree, starting from X, trying to show the coords missing
        # For all depends_on -> if solved stop, if not look through it's own dependence
        # Favour keeping nodes with one dependance (at X), between with 2 or 1 dependance in the tree or outside (same 2, 1 or 0 depedance already in the tree)
        # Look at the remaining nodes what can help to solve them, probably looking 2/3 nodes deeper 
        self.solved_coords = {}
        self.read_instructions()
        for instructions in self.instruction_set.values():
            if len(instructions) < 2:
                continue
            merged_point = False
            for main_instruction in instructions:
                # Checked against input: this tricks only work once per point
                # No need to try further for the same point, test the next point
                if merged_point:
                    merged_point = False
                    break

                if main_instruction.type != InstructionType.BETWEEN:
                    continue
                for other_instruction in instructions:
                    if other_instruction.type != InstructionType.BETWEEN:
                        continue
                    # Same instruction
                    main_dependencies = set(main_instruction.depends_on)
                    other_dependencies = set(other_instruction.depends_on)
                    common_instruction = main_dependencies.intersection(other_dependencies)
                    if len(common_instruction) != 1:
                        # Either disjoint or same
                        continue
                    
                    # Same point between two points, one is the same the other is different
                    # Meaning the two different dependencies are, in fact, the same point
                    
                    merged_point = True
                    # self.log("\nFound one:")
                    # self.log(main_instruction)
                    # self.log(other_instruction)
                    self.merge_points((main_dependencies | other_dependencies) - common_instruction)

                    break

        x = self.solve_x()

        return x


    def save_instruction_in_set(self, instruction_name: str, instruction: LocationInstruction):
        self.set_instruction(instruction_name, instruction)

        for c in instruction.corrolaries():
            self.set_instruction(c.name, c)

    def set_instruction(self, instruction_name: str, instruction: LocationInstruction):
        if instruction_name not in self.instruction_set:
            self.instruction_set[instruction_name] = []

        self.instruction_set[instruction_name].append(instruction)
        if instruction.is_solved: 
            self.solved_coords[instruction_name] = instruction.coords
    
    def list_instructions(self):
        for instructions in self.instruction_set.values():
            for i in instructions:
                yield i

    def solve_instruction(self, location: str) -> Coord:
        instruction = self.instruction_set[location]
        if not instruction.is_solved:
            instruction.solve(
                [self.solve_instruction(i) for i in instruction.depends_on]
            )
        return instruction.coords

    # def solve_double_between(self, i: LocationInstruction):
    #     if i.type != InstructionType.BETWEEN:
    #         return False
    #     for d in i.depends_on:
    #         extremity = self.instruction_set[d]
    #         if extremity.type != InstructionType.MIRROR:
    #             continue
    #         if i.name in list(extremity.between_points):
    #             # Find the two extremities
    #             self.log("\n")
    #             self.log(i)
    #             self.log(i.between_points[0]) 
    #             self.log(i.name)
    #             self.log(i.between_points[1]) 

    #             self.log(extremity)
    #             self.log(extremity.name)
    #             self.log(extremity.between_points[0])
    #             self.log(extremity.between_points[1])
    #             return True
    #     return False

    def solve_x(self):
        # return 1
        previous_turn = []
        solved = len(self.solved_coords)
        while True:
            self.log(solved)
            for i in self.list_instructions():
                if i.is_solved: 
                    if i.name == "x":
                        return i.coords
                    continue
                if not all(d in self.solved_coords for d in i.depends_on):
                    continue
                i.solve([
                    self.solved_coords[d] for d in i.depends_on
                ])
                self.solved_coords[i.name] = i.coords

            if len(self.solved_coords) == solved:
                break
            solved = len(self.solved_coords)
        # self.log(not_solved)
        return 1
    
    def merge_points(self, points: set[str]):
        if len(points) != 2:
            raise ValueError

        points_to_merge = list(points)
        point_to_remove, point_to_keep = points_to_merge[0], points_to_merge[1]

        # self.log(self.instruction_set[point_to_remove])
        # self.log(self.instruction_set[point_to_keep])
        # If already solved change it's index there
        if point_to_remove in self.solved_coords:
            if point_to_keep in self.solved_coords:
                raise ValueError
            self.solved_coords[point_to_keep] = self.solved_coords.pop(point_to_remove)

        # Merge the points instructions
        for instruction in self.instruction_set[point_to_remove]:
            instruction.name = point_to_keep
            self.instruction_set[point_to_keep].append(instruction)

        # Empty, not remove, to avoid changing dict size while looping through it
        self.instruction_set[point_to_remove] = []

        # Loop through all instructions to update their dependencies
        for instruction in self.list_instructions():
            if instruction.name == point_to_keep:
                continue
            instruction.update_dependencies(point_to_remove, point_to_keep)
        # self.log(self.instruction_set[point_to_remove])
        # self.log(self.instruction_set[point_to_keep])