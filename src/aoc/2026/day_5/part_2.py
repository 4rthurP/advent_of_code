import sys

from .commons import AOC2026Day5, FancyButton  # ty: ignore[import-not-found]

# Solving the puzzle takes 4606 nested calls
sys.setrecursionlimit(5_000)

class AOC2026Day5Part2(AOC2026Day5):
    verbose_output = True
    answer = 41656435
    example_answer = 35332647
    
    possible_timers: set

    def press_buttons(self, button_to_press: FancyButton, timer: int = 0):
        new_timer = button_to_press.press(timer)
        if new_timer >= 10_000 or new_timer in self.possible_timers:
            # If the timer exceeds the limit we stop there
            # If the timer as already been found we also stop there to avoid looping and re-trying already tried pathways
            return

        self.possible_timers.add(new_timer)
        # We continue pressing buttons
        for button in self.fancy_buttons:
            self.press_buttons(button, new_timer)


    def solve(self):
        fancy_buttons = self.read_manual()
        self.possible_timers = set()
        for button in fancy_buttons:
            self.press_buttons( button)

        return sum(self.possible_timers)
