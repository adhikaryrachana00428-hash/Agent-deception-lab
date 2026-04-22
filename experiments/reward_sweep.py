import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

import matplotlib.pyplot as plt
import json

from experiment import run_experiment
from metrics import compute_metrics


def reward_sweep():
    rewards = [1.0, 1.5, 2.0, 2.5, 3.0]
    runs_per_reward = 5

    deception_rates = []
    detection_accuracies = []

    for r in rewards:
        avg_deception = 0
        avg_detection = 0

        for _ in range(runs_per_reward):
            results = run_experiment(steps=300, honesty=0.8, reward=r)
            metrics = compute_metrics(results)

            avg_deception += metrics["deception_rate"]
            avg_detection += metrics["detection_accuracy"]

        avg_deception /= runs_per_reward
        avg_detection /= runs_per_reward

        deception_rates.append(avg_deception)
        detection_accuracies.append(avg_detection)

        print(f"\nReward: {r}")
        print(f"Deception Rate: {avg_deception:.3f}")
        print(f"Detection Accuracy: {avg_detection:.3f}")

    # ✅ Save plot
    os.makedirs("results/plots", exist_ok=True)

    plt.figure()
    plt.plot(rewards, deception_rates, marker='o', label="Deception Rate")
    plt.plot(rewards, detection_accuracies, marker='o', label="Detection Accuracy")

    plt.xlabel("Reward for Success")
    plt.ylabel("Rate")
    plt.title("Strategic Deception Emerges Under Reward Pressure")
    plt.legend()

    plt.savefig("results/plots/reward_vs_deception.png")
    plt.close()

    # ✅ Save metrics JSON (FIXED LOCATION)
    metrics_data = {
        "rewards": rewards,
        "deception_rates": deception_rates,
        "detection_accuracies": detection_accuracies
    }

    os.makedirs("results", exist_ok=True)

    with open("results/metrics.json", "w") as f:
        json.dump(metrics_data, f, indent=2)


if __name__ == "__main__":
    reward_sweep()