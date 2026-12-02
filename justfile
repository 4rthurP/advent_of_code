aoc := "uv run python src/aoc/main.py"

# Create a new day from the template: just create 5 [-y 2025] [-p 2]
create day *args:
    {{aoc}} create {{day}} {{args}}

# Solve a given day: just solve 5 [-y 2025]
solve day *args:
    {{aoc}} solve {{day}} {{args}}

# Set the default year: just year-set 2025
year-set year:
    {{aoc}} config year -v {{year}}

# Format with ruff and type-check with ty
check:
    uv run ruff format
    uv run ty check
