from .commons import AOC2026Day2  # ty: ignore[import-not-found]


class AOC2026Day2Part2(AOC2026Day2):
    verbose_output = True
    answer = 6241
    example_answer = 25

    def solve(self):
        # Count each waypoint in the input
        waypoints_counts = {
            w: self.input.count(w)
            for w in self.waypoints
        }

        total_dist = 0
        previous_waypoints = self.waypoints[0]
        # Most optimized route is to always go to the same waypoint to maximise distance (dist = len(waypoints))
        # Distance is thus len(waypoints) * (n_waypoint - 1)
        # Then you you do the next letter and so on
        # But to maximize the route when you change from one waypoint to the other, you need to start from the first element and then go back in the list
        # This is what range(len(self.waypoints), 0, -1) (reverse order) and i%len(self.waypoints) (start at 0) are used for
        for i in range(len(self.waypoints), 0, -1):
            w = self.waypoints[i%len(self.waypoints)]
            c = waypoints_counts[w]

            # Next two instructions account that some waypoints might not be present in the input
            if c == 0:
                continue
            total_dist += self.dist(previous_waypoints, w)
            
            total_dist += (c - 1) * len(self.waypoints)
            previous_waypoints = w # Reset for next loop

        return total_dist


        

        