from pathlib import Path

from aoc.core.config import load_config


def create_aoc_puzzle(
    day: int, year: int | None = None, parts: int = 2
) -> tuple[bool, str]:
    year_folder = Path(__file__).parent.parent / str(year)
    puzzle_folder = year_folder / f"day_{day}"
    input_folder = year_folder / "inputs"

    for f in [puzzle_folder, input_folder]:
        f.mkdir(parents=True, exist_ok=True)

    input_file = input_folder / f"day_{day}.txt"
    example_input_file = input_folder / f"day_{day}_example.txt"

    if not year_folder.exists():
        return False, "Year folder does not exist."

    template_file = year_folder / "puzzle_template.py"
    commons_template_file = year_folder / "commons.py"

    if not template_file.exists() or not commons_template_file.exists():
        return False, "Template file does not exist."

    puzzle_folder.mkdir(exist_ok=True)

    # Copy commons (day) template
    commons_file = puzzle_folder / "commons.py"
    if not commons_file.exists():
        with commons_template_file.open("r") as template:
            template_content = template.read()

        commons_content = template_content.replace("DayX", f"Day{day}")

        with commons_file.open("w") as commons:
            commons.write(commons_content)

    # Copy template for each part
    is_first_generated = True
    for part in range(1, parts + 1):
        part_file = puzzle_folder / f"part_{part}.py"
        if part_file.exists():
            continue  # Easily create part one and re-run to create part two

        with template_file.open("r") as template:
            template_content = template.read()

        part_content = template_content.replace("DayX", f"Day{day}").replace(
            "PartX", f"Part{part}"
        )

        # Only the first part generated in this run is active right away,
        # the following ones stay inactive until the previous part is solved
        if is_first_generated:
            part_content = "".join(
                line
                for line in part_content.splitlines(keepends=True)
                if not line.strip().startswith("is_inactive")
            )
            is_first_generated = False

        with part_file.open("w") as part:
            part.write(part_content)

    # Create empty input file
    if not input_file.exists():
        with input_file.open("w") as input:
            input.write("")

    # Create empty example input file
    if not example_input_file.exists():
        with example_input_file.open("w") as example_input:
            example_input.write("")

    return True, "AOC puzzle structure created successfully."


def set_config(key: str, value: str) -> str | None:
    config = load_config()
    return config.set(key, value)


def get_config(key: str) -> str | None:
    config = load_config()
    return config.get(key)
