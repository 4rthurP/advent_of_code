from aoc.core.puzzle import AOCPuzzle


class AOC2026Day2(AOCPuzzle):
    waypoints: list[str] = ["r","o","y","g","b","v"]  # noqa: RUF012

    def dist(self, start: str, goal: str):
        start_pos = self.waypoints.index(start)
        goal_pos = self.waypoints.index(goal)
        if start_pos == goal_pos:
            return len(self.waypoints)
        if start_pos < goal_pos:
            return goal_pos - start_pos
        return len(self.waypoints) - start_pos + goal_pos
