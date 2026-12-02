import math
import re
from itertools import product
from math import ceil, floor
from typing import TYPE_CHECKING, Any

from aoc.commons.maths import is_almost_integral
from aoc.core.puzzle import AOCPuzzle

if TYPE_CHECKING:
    from collections.abc import Iterable


class System:
    system: list[float | int]
    non_leading_zero: int | None
    solution: int | None

    def __init__(self, system: list[float | int]):
        self.system = system
        self.solution = None
        self.find_non_leading_zero()

    def __repr__(self):
        return f"System {self.system}"

    def __getitem__(self, index: int):
        return self.system[index]

    def __setitem__(self, index: int, value: float):
        self.system[index] = value

    def __iter__(self):
        return iter(self.system)

    def __len__(self):
        return len(self.system)

    def __add__(self, value: float | System):
        if isinstance(value, System):
            self.system = [var + value[i] for i, var in enumerate(self.system)]
            return self

        self.system = [var + value for var in self.system]
        return self

    def __sub__(self, value: float | System):
        if isinstance(value, System):
            self.system = [var - value[i] for i, var in enumerate(self.system)]
            return self

        self.system = [var - value for var in self.system]
        return self

    def __mul__(self, value: float):
        self.system = [var * value for var in self.system]
        return self

    @property
    def joltage(self):
        return self[-1]

    def set_solution(self, solution: int):
        self.solution = int(solution)

    def find_non_leading_zero(self):
        for col, n in enumerate(self.system):
            if n != 0:
                self.non_leading_zero = col
                return

        self.non_leading_zero = None

    def reduce(self, reference: System):
        if reference.non_leading_zero is None:
            return
        factor = (
            self.system[reference.non_leading_zero]
            / reference[reference.non_leading_zero]
        )

        for i in range(len(reference)):
            self[i] -= factor * reference[i]

        self.find_non_leading_zero()

    def find_solution(self):
        # It's a free variable
        if self.non_leading_zero is None:
            return None

        # It depends on one of the free variables
        for n in range(self.non_leading_zero + 1, len(self.system) - 1):
            if not math.isclose(self[n], 0, abs_tol=0.01):
                return None

        # We can give a solution
        self.solution = round(self[-1] / self[self.non_leading_zero])
        return self.solution

    def count_presses(self, free_variables_presses: dict[int, int]) -> int | None:
        if self.solution is not None:
            return self.solution

        if self.non_leading_zero is None:
            return 0

        total = self[-1]
        for variable, value in free_variables_presses.items():
            total -= self[variable] * value

        if math.isclose(total, 0, abs_tol=0.01):
            total = 0
        if total < 0:
            return None

        return total / self[self.non_leading_zero]


class Light:
    n: int
    target: list[bool]
    current_state: list[bool]

    def __init__(self, lights_instruction: Any):
        if lights_instruction is None:
            raise TypeError("Expected light to be a string")
        self.n = len(str(lights_instruction))
        self.target = [char == "#" for char in lights_instruction]
        self.reset()

    def __repr__(self):
        if self.is_lit:
            return f"Lights are on !! {self.state}"
        return f"Lights target {self.target} - Lights state {self.current_state}"

    @property
    def is_lit(self):
        return self.current_state == self.target

    @property
    def state(self):
        lights_schema = ["#" if light else "." for light in self.current_state]
        return f"[{''.join(lights_schema)}]"

    def reset(self):
        self.current_state = [False for _ in range(self.n)]

    def switch_lights(self, buttons: list[int]):
        for press in buttons:
            self.current_state[press] = not self.current_state[press]


class Button:
    buttons: list[int]

    max_joltage_presses: int | None
    min_joltage_presses: int = 0

    is_free_variable: bool = True
    solution: int | None

    def __init__(self, button_instruction: str):
        self.buttons = [int(button) for button in button_instruction.split(",")]
        self.max_joltage_presses = None
        self.solution = None

    def __repr__(self):
        return f"Button targets {self.buttons}. !! Do not press more than {self.max_joltage_presses} times, machine breakage risk !!"

    @property
    def range(self):
        if self.max_joltage_presses is None:
            raise ValueError("Max presses is not set.")
        return range(int(self.min_joltage_presses), int(self.max_joltage_presses) + 1)

    @property
    def has_solution(self):
        return self.solution is not None

    def targets(self, position: int):
        return position in self.buttons

    def press(self, n_presses: int = 1):
        return self.buttons if n_presses % 2 == 1 else [0]

    def set_max_presses(self, n: int):
        "Keep the minimum value given to make sure a button is not pressed too many times."
        if n < 0:
            raise ValueError(n)
        if self.max_joltage_presses is None or n < self.max_joltage_presses:
            self.max_joltage_presses = n

    def set_min_presses(self, n: int):
        if n <= self.min_joltage_presses:
            return
        self.min_joltage_presses = n


class JoltageIndicator:
    n_indicators: int
    jolts_target: list[int]

    def __init__(self, joltage_instructions: Any):
        self.jolts_target = [int(jolt) for jolt in joltage_instructions.split(",")]
        self.n_indicators = len(self.jolts_target)

    def __repr__(self):
        return f"Jolts target {self.jolts_target}"

    def __len__(self):
        return len(self.jolts_target)

    def maximum_joltage(self):
        return max(self.jolts_target)


class Machine:
    lights: Light
    buttons: list[Button]
    joltage: JoltageIndicator

    codex: list[System]
    free_variables: list[int]
    n_solutions: int = 0

    def __init__(self, instructions: str):
        lights_pattern = re.search(r"\[([^\]]+)\]", instructions)
        jolt_pattern = re.search(r"\{([^}]+)\}", instructions)
        if lights_pattern is None or jolt_pattern is None:
            raise TypeError("Pattern should not be None.")

        self.lights = Light(lights_pattern.group(1))
        self.joltage = JoltageIndicator(jolt_pattern.group(1))

        self.buttons = []
        for match in re.findall(r"\(([^)]+)\)", instructions):
            self.buttons.append(Button(match))

    def __repr__(self):
        return f"Machine with {self.n_lights} lights ({self.lights}), {self.n_buttons} buttons and a Joltage of {self.joltage}"

    @property
    def n_lights(self):
        return self.lights.n

    @property
    def n_buttons(self):
        return len(self.buttons)

    @property
    def is_started(self):
        return self.lights.is_lit

    @property
    def lights_state(self):
        return self.lights.state

    def play_with_buttons(self, buttons_sequence: list) -> bool:
        self.lights.reset()
        for button_position in buttons_sequence:
            self.lights.switch_lights(self.buttons[button_position].press())

        return self.lights.is_lit

    async def apply_science(self):
        codex = []
        self.debug_systems = []
        # Each joltage level equates to one system of equation for a given joltage counter
        for i in range(self.n_lights):
            # Each system will track if the button triggers the joltage counter or not
            system: list[float | int] = [
                1 if button.targets(i) else 0 for button in self.buttons
            ]
            # And the number of times the joltage counter needs to be triggered
            system.append(self.joltage.jolts_target[i])

            self.debug_systems.append(system.copy())
            codex.append(System(system))

        self.codex = codex

    async def bop_it(self):
        "Button Optimization Procedure - Register the max number of presses for each button"
        for i, button in enumerate(self.buttons):
            for system in self.codex:
                if system[i] != 0:
                    button.set_max_presses(system.joltage)

    async def activate_drs(self):
        "Drastik Reduction System - Recursively shapes the matrix toward a row echelon"
        for row in range(len(self.codex)):
            system = self.codex[row]
            for inner_row in range(row + 1, len(self.codex)):
                system, new_system = await self._reduce(self.codex[inner_row], system)
                self.codex[row] = system
                self.codex[inner_row] = new_system

        return self.codex

    async def _reduce(
        self,
        system_a: System,
        system_b: System,
    ) -> tuple[System, System]:
        if system_b.non_leading_zero is None:
            return system_a, system_b
        if system_a.non_leading_zero is None:
            return system_b, system_a

        # No reduction is needed, simply return the ordered systems
        if system_a.non_leading_zero != system_b.non_leading_zero:
            if system_a.non_leading_zero < system_b.non_leading_zero:
                return system_a, system_b
            return system_b, system_a

        small_system = system_b
        big_system = system_a
        # Find the system to keep at the top and the one to reduce
        for col in range(len(system_a) - 1):
            if system_a[col] == system_b[col]:
                continue
            if (
                abs(system_a[col]) < abs(system_b[col]) or system_b[col] == 0
            ) and system_a[col] != 0:
                break

            small_system = system_a
            big_system = system_b
            break

        small_system.reduce(big_system)
        return big_system, small_system

    async def use_bts(self):
        "Back Template Substitution - Back substitutes lower ranks rows in all rows above."
        for i, reference in enumerate(self.codex):
            # Empty systems
            if reference.non_leading_zero is None:
                continue

            # Adds this variable to the list of non free variables
            self.buttons[reference.non_leading_zero].is_free_variable = False

            # Swith to a positive value in front
            if reference[reference.non_leading_zero] < 0:
                reference *= -1

            # Reduce other systems using this one
            for system in self.codex[:i]:
                if system[reference.non_leading_zero] == 0:  # ty:ignore[invalid-argument-type]
                    continue
                system.reduce(reference)

    async def holmes_protocole(self):
        "Hyper Overly Laborious and Meticulous Equation Solver - Pass through each system to see if they have a solution"
        for system in self.codex:
            if system.non_leading_zero is None:
                continue
            button = self.buttons[system.non_leading_zero]
            button.solution = system.find_solution()
            if button.has_solution:
                self.n_solutions += 1

        self.free_variables = [
            i for i, button in enumerate(self.buttons) if button.is_free_variable
        ]

    async def mini_maxi_magigua(self):
        "Magic imbused min-maxer - Try to frame the min and max values of each free variables"
        for variable in self.free_variables:
            # Find if this variable is in one of the above systems
            for i in range(min(variable, len(self.codex))):
                system = self.codex[i]
                if system.non_leading_zero is None:
                    continue
                if system.non_leading_zero >= variable:
                    break

                # Find if there is a codependant free variable
                has_codependance = False
                for j in range(system.non_leading_zero + 1, len(system) - 1):
                    if j == variable:
                        continue
                    if system[j] != 0:
                        has_codependance = True
                        break
                if has_codependance:
                    continue

                # Else frame min/max presses
                value = system[variable]
                if value == 0:
                    continue

                button = self.buttons[variable]
                presses = system.joltage / value

                if value > 0 and system.joltage > 0:
                    presses = floor(presses)
                    if system[system.non_leading_zero] > 0:
                        button.set_max_presses(presses)
                    else:
                        button.set_min_presses(presses)
                if value < 0 and system.joltage < 0:
                    presses = ceil(presses)
                    if system[system.non_leading_zero] > 0:
                        button.set_min_presses(presses)
                    else:
                        button.set_max_presses(presses)

    async def solve(self):
        "Duh it solved our problem with the joltage counters"
        if len(self.free_variables) == 0:
            return round(
                sum(
                    [
                        button.solution
                        for button in self.buttons
                        if button.solution is not None
                    ]
                )
            )

        max_joltage = self.joltage.maximum_joltage()
        answer = None

        for presses in self.enumerate_free_variables_presses():
            variables_presses = {
                var: presses[i] for i, var in enumerate(self.free_variables)
            }

            button_presses = {}
            n_presses = sum(presses)
            for system in self.codex:
                buttons_pressed = system.count_presses(variables_presses)
                button_presses[system.non_leading_zero] = buttons_pressed

                # Remove invalid scenarii
                if buttons_pressed is None or not is_almost_integral(
                    buttons_pressed, tolerance=0.01
                ):
                    n_presses = None
                    break

                n_presses += round(buttons_pressed)

            if n_presses is None or n_presses < 0 or n_presses < max_joltage:
                continue
            # Early return if we found a solution that can start the machine with the minimun feasible number of presses
            if n_presses == max_joltage:
                return n_presses
            if answer is None:
                answer = n_presses
            answer = min(answer, n_presses)

        return answer

    def enumerate_free_variables_presses(self) -> Iterable:
        return product(
            *[self.buttons[variable].range for variable in self.free_variables]
        )


class AOC2025Day10(AOCPuzzle):
    pass
