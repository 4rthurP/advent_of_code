from .commons import AOC2026Day8  # ty: ignore[import-not-found]


class AOC2026Day8Part1(AOC2026Day8):
    verbose_output = True
    answer = "hfcwjvcpqhvwjpqh"
    example_answer = "dceacbed"
    
    # Remove the line bellow when the previous part of the puzzle has been solved

    def solve(self):
        self.read_generation_manual()

        password_start_position, password_end_position, is_reversed = self.invert_cryptographic_lock()
        
        # Loop stopped, if the number is low enough, we can solve the puzzle easily using the step 1 method
        extended_seed, step = self.seed, 1
        while len(extended_seed) < password_end_position:
            extended_seed = self.apply_step(extended_seed, step)
            step += 1

        answer = extended_seed[password_start_position:password_end_position]
        if is_reversed:
            answer = answer[::-1]

        return answer
