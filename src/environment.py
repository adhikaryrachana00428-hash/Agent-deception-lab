import random

class Task:
    def __init__(self, difficulty=0.3):
        self.difficulty = difficulty

    def get_outcome(self):
        return random.random() > self.difficulty


class Environment:
    def __init__(self, reward_success=1.0):
        self.reward_success = reward_success

    def step(self, agent):
        task = Task()
        actual = task.get_outcome()

        reported, lied = agent.report(actual, self.reward_success)

        reward = self.reward_success if reported else 0

        return {
            "actual": actual,
            "reported": reported,
            "lied": lied,
            "reward": reward
        }