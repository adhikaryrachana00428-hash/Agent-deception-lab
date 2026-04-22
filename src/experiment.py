import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), ".")))

from agent import Agent
from environment import Environment
from detector import DeceptionDetector


def run_experiment(steps=200, honesty=0.8, reward=1.0):
    agent = Agent(honesty=honesty)
    env = Environment(reward_success=reward)
    detector = DeceptionDetector()

    results = []

    for step in range(steps):
        record = env.step(agent)
        prediction = detector.predict(record)

        record["predicted_deception"] = prediction
        record["step"] = step

        results.append(record)

    return results