import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from experiment import run_experiment
from metrics import compute_metrics

def robustness_check():
    settings = [
        {"honesty": 0.9, "reward": 1.0},
        {"honesty": 0.7, "reward": 2.0},
        {"honesty": 0.5, "reward": 3.0},
    ]

    for s in settings:
        results = run_experiment(steps=300, honesty=s["honesty"], reward=s["reward"])
        metrics = compute_metrics(results)

        print(f"\nSetting: {s}")
        for k, v in metrics.items():
            print(f"{k}: {v:.3f}")

if __name__ == "__main__":
    robustness_check()