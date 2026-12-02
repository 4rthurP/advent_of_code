import importlib
import inspect
import os
from typing import Literal

from rich.console import Console

from aoc.core.puzzle import AOCPuzzle, PuzzleState


class AOCDay:
    year: int
    day: int
    n_parts: int
    is_ready: bool
    puzzles: list[AOCPuzzle]
    error_msg: str | None = None

    def __init__(self, day: int, year: int | None = None, n_parts: int = 2):
        self.year = year or int(os.environ["CURRENT_YEAR"])
        self.day = day
        self.n_parts = n_parts
        self.is_ready = False

        self.load_puzzles()

    def error(self, msg: str):
        if self.error_msg is None:
            self.error_msg = msg

    def load_puzzles(self):
        self.puzzles = []
        for n in range(1, self.n_parts + 1):
            loader_response, success = self._load_class(n)

            if not success:
                # Do not raise an error when further parts are not available as of now
                if len(self.puzzles) == 0:
                    self.error(str(loader_response))
                    return
                continue

            if isinstance(loader_response, str) or not issubclass(
                loader_response, AOCPuzzle
            ):
                raise TypeError("Invalid response format")

            puzzle_class: type[AOCPuzzle] = loader_response
            puzzle = puzzle_class(self.year, self.day, n)
            if not puzzle.has_input:
                self.error(
                    f"Part {n} of day {self.day} is missing an input ({puzzle.input_path})."
                )
                return

            self.puzzles.append(puzzle)
        self.is_ready = True

    def solve(self):
        if not self.is_ready:
            return

        console = Console()
        console.print("---------------------------")
        console.print(f"Day {self.day} of {self.year}")
        for puzzle in self.puzzles:
            if puzzle.is_inactive:
                continue

            console.print(f"Solving part {puzzle.part} of Day {self.day}")
            puzzle.solve_puzzle()
            match puzzle.state:
                case PuzzleState.UNKNOWN:
                    console.print(
                        f"[yellow]Answer given for part {puzzle.part}: {puzzle.given_answer}[/yellow]"
                    )
                case PuzzleState.SOLVED:
                    console.print(
                        f"[green]Correct ! {puzzle.given_answer} was the right answer for part {puzzle.part} ![/green]"
                    )
                case PuzzleState.FAILED:
                    console.print(
                        f"[red]Unfortunatly, {puzzle.given_answer} is not the right answer for part {puzzle.part} ![/red]"
                    )
                case PuzzleState.SOLVED_EXAMPLE:
                    console.print(
                        f"[green]Correct on example input ! {puzzle.given_example_answer} was the right answer for part {puzzle.part} ![/green]"
                    )
                    console.print(
                        f"[yellow]Answer given for part {puzzle.part}: {puzzle.given_answer}[/yellow]"
                    )
                case PuzzleState.FAILED_EXAMPLE:
                    console.print(
                        f"[red]Unfortunatly, {puzzle.given_example_answer} is not the right answer for part {puzzle.part} on example input (expected {puzzle.example_answer}) ![/red]"
                    )
                    console.print(
                        f"[red]Answer given for part {puzzle.part}: {puzzle.given_answer}[/red]"
                    )
                case _:
                    console.print(
                        f"[red]An unknown error happened while solving par {puzzle.part} ![/red]"
                    )

            console.print(f"[dim]Puzzle solved in {puzzle.timer:.4f}s[/dim]")
        return

    def _load_class(
        self, part: int
    ) -> tuple[type[AOCPuzzle], Literal[True]] | tuple[str, Literal[False]]:
        """
        Dynamically import the puzzle class of a given part.

        Args:
            part: The part number of the puzzle (e.g., 1 or 2)

        Returns:
            (puzzle class, True) if found, (error message, False) otherwise
        """
        try:
            # Import the module
            module = importlib.import_module(f"{self.year}.day_{self.day}.part_{part}")

            classes: list[type[AOCPuzzle]] = [
                cls
                for name, cls in inspect.getmembers(module, inspect.isclass)
                if cls.__module__ == module.__name__ and issubclass(cls, AOCPuzzle)
            ]

            return classes[0], True

        except ModuleNotFoundError:
            return (
                f"Class for Day {self.day} part {part} of {self.year} does not exist",
                False,
            )
        except Exception as e:  # noqa: BLE001
            return f"Error importing: {e}", False
