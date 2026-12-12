import re
from math import ceil

from aoc.commons.maths import SecondDegreeEquation
from aoc.core.puzzle import AOCPuzzle


class AOC2026Day8(AOCPuzzle):
    seed: str
    password_start: int
    password_length: int

    @property
    def target_length(self):
        return self.password_length + self.password_start
    
    def read_generation_manual(self):
        input = self.input
        seed = re.search("Seed: ([a-z]+)\\b", input)
        password_start = re.search("Password start: ([0-9]+)\n", input)
        password_length = re.search("length: ([0-9]+)", input)
        if seed is None or password_length is None or password_start is None:
            raise ValueError

        self.seed = seed[1]
        self.password_length = int(password_length[1])
        self.password_start = int(password_start[1])

    def apply_step(self, seed: str, step: int = 1):
        new_seed = seed[step-1:2*step-1]
        return f"{seed}{new_seed[::-1]}"

    def step_changes(self, step: int):
        seed_start = step-1
        seed_end = 2*step-1

        previous_step = step - 1
        new_start_position=len(self.seed) + previous_step*(previous_step+1)/2
        new_end_position = new_start_position+step

        return int(seed_start), int(seed_end), int(new_start_position), int(new_end_position)

    def invert_cryptographic_lock(self):
        # Get the indexes (and position) at which we will find the answer at the end
        password_start_position = self.password_start - 1 
        password_end_position = self.password_start + self.password_length - 1
        is_reversed = False
        
        while password_start_position > 0:
            # Find which step will generate the start position
            step = ceil(SecondDegreeEquation(1, 1, -2*password_start_position).solve()[1])

            # Check where the seed is taken from the original seed at this exact step
            old_start, old_end, new_start, new_end = self.step_changes(step)

            # Check the answer is fully contained by seed generated at this step
            if new_start > password_start_position or new_end < password_end_position:
                break

            # Inverse the position of the string in the original seed
            password_start_position, password_end_position = old_start + new_end - password_end_position, old_end - (password_start_position - new_start)
            is_reversed = not is_reversed

        return password_start_position, password_end_position, is_reversed