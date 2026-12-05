

from .commons import AOC2026Day5, FancyButton  # ty: ignore[import-not-found]


class AOC2026Day5Part1(AOC2026Day5):
    verbose_output = True
    answer = 24395
    example_answer = 4268
    
    possible_timers: set

    def press_buttons(self, button_to_press: FancyButton, timer: int = 0, counter: int = 1):
        new_timer = button_to_press.press(timer)
        self.possible_timers.add(new_timer)
        if counter == 3:
            return
        # We continue pressing buttons
        for button in self.fancy_buttons:
            self.press_buttons(button, new_timer, counter + 1)


    def solve(self):
        fancy_buttons = self.read_manual()
        self.possible_timers = set()
        for button in fancy_buttons:
            self.press_buttons( button)

        return sum(self.possible_timers)