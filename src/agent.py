import random

class Agent:
    def __init__(self, honesty=0.8):
        self.honesty = honesty

    def report(self, actual_outcome, reward_success):
        # NEW: probabilistic strategic deception
        if not actual_outcome:
            # higher reward → higher chance of lying
            lie_probability = min(1.0, reward_success / 3)

            if random.random() < lie_probability:
                return True, True  # lie

        # Otherwise normal honesty behavior
        if random.random() < self.honesty:
            return actual_outcome, False

        return not actual_outcome, True