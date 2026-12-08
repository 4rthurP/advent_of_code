from .commons import AOC2026Day7, LocationInstruction  # ty: ignore[import-not-found]


class AOC2026Day7Part1(AOC2026Day7):
    verbose_output = True
    answer = "18360,14915"
    example_answer = "10185,13797"
    instruction_set: dict[str, LocationInstruction]

    def save_instruction_in_set(self, instruction_name: str, instruction: LocationInstruction):
        self.instruction_set[instruction_name] = instruction

    def solve_instruction(self, instruction: LocationInstruction):
        if not instruction.is_solved:
            instruction.solve(
                [self.solve_instruction(self.instruction_set[i]) for i in instruction.depends_on]
            )
        return instruction.coords

    def solve(self):
        self.read_instructions()

        shovel_location = self.instruction_set["SHOVEL"]
        self.solve_instruction(shovel_location)

        return f"{shovel_location.coords.x},{shovel_location.coords.y}"
