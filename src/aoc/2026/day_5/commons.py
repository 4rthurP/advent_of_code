import re
from math import floor

from aoc.core.puzzle import AOCPuzzle


class AOC2026Day5(AOCPuzzle):
    fancy_buttons: list[FancyButton]

    def read_manual(self) -> list[FancyButton]:
        self.fancy_buttons = [
            self.build_button(instruction)
            for instruction in re.findall(r"\[([^\]]*)\]", self.input)
        ]
        return self.fancy_buttons

    def build_button(self, instruction: str) -> FancyButton:
        if instruction == "oct":
            return OctalButton()

        if instruction == "bksp":
            return BksptButton()

        digits = re.findall(r"\d", instruction)
        if re.search("^\\*[0-9]$", instruction) is not None:
            return MultiplyButton(int(digits[0]))
        if re.search("^/[0-9]$", instruction) is not None:
            return DivideButton(int(digits[0]))
        if re.search("^[0-9]->[0-9]$", instruction) is not None:
            return ReplaceButton(int(digits[0]), int(digits[1]))
        return SingleDigitButton(int(digits[0]))


class FancyButton:
    digit: int
    name: str

    def __repr__(self):
        return f"{self.name} Button: {self.digit}"

    def press(self, timer: int) -> int:
        return 1
        

class SingleDigitButton(FancyButton):
    name = "Single Digit"
    
    def __init__(self, digit: int):
        self.digit = digit
        return

    def press(self, timer: int) -> int:
        return self.digit if timer == 0 else int(f"{timer}{self.digit}")

class MultiplyButton(FancyButton):
    name = "Multiply"
    def __init__(self, digit: int):
        self.digit = digit
        return

    def press(self, timer: int) -> int:
        return timer * self.digit

class DivideButton(FancyButton):
    name = "Divide"
    def __init__(self, digit: int):
        self.digit = digit
        return

    def press(self, timer: int) -> int:
        return floor(timer / self.digit)

class ReplaceButton(FancyButton):
    name = "Replace"
    new_digit: int
    def __init__(self, digit: int, new_digit: int):
        self.digit = digit
        self.new_digit = new_digit
        return

    def __repr__(self):
        return f"{self.name} Button: {self.digit} replaced by {self.new_digit}"

    def press(self, timer: int) -> int:
        return int(str(timer).replace(str(self.digit), str(self.new_digit)))

class OctalButton(FancyButton):
    def __init__(self):
        return

    def __repr__(self):
        return "Octal Button"

    def press(self, timer: int) -> int:
        return int(oct(timer)[2:])

class BksptButton(FancyButton):
    def __init__(self):
        return

    def __repr__(self):
        return "BKSPT Button"

    def press(self, timer: int) -> int:
        if timer < 10:
            return 0
        return int(str(timer)[:-1])