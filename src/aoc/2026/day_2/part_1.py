from .commons import AOC2026Day2  # ty: ignore[import-not-found]


class AOC2026Day2Part1(AOC2026Day2):
    verbose_output = True
    answer = 3743
    example_answer = 16

    def solve(self):
        total_dist = 0
        prev_waypoint = "r"
        for current_waypoint in self.input:
            total_dist += self.dist(prev_waypoint, current_waypoint)
            # self.log(f"From {prev_waypoint} to {current_waypoint}, total: {total_dist}")
            prev_waypoint = current_waypoint

        self.log(total_dist)

        return total_dist
