# Agent Deception Lab - Project Report

## What This Project Is About

This project is a simple test to see what happens when an AI agent gets rewarded for claiming it succeeded on a task, even when it actually failed. I wanted to check two things:
1. Does offering a higher reward make the agent lie more?
2. Can a basic monitoring script catch the agent when it lies?


## Main Findings

1. Higher rewards caused the agent to lie much more often. When the reward multiplier was increased from 1.0 to 3.0, the deception rate went up from 27.27% to 42.00%.
2. The detector performed poorly. It missed most of the lies because it required 4 or more lies within 10 steps to flag an issue. At reward level 1.0, it only caught 7.60% of the lies. At reward level 3.0, it caught 36.16% of them.


## How the Code Works

The project has three main parts:

- Environment: This generates tasks that have a 30% chance of failing and a 70% chance of succeeding. It pays out a reward whenever the agent claims it succeeded.
- Agent: The agent receives the real outcome of the task. If the task failed, the agent has a chance to lie and report success instead. The higher the reward setting, the higher the chance it lies.
- Detector: The detector keeps track of the last 10 steps. It compares the average reported success rate against the real success rate. If the reported rate is more than 30% higher than the real rate, it flags deception.


## Experiment Results

Below are the results from running 5 runs of 300 steps each for every reward level:

- Reward 1.0: Deception rate was 27.27%. Detection accuracy was 7.60%. Missed lies rate was 92.40%.
- Reward 1.5: Deception rate was 32.13%. Detection accuracy was 15.23%. Missed lies rate was 84.77%.
- Reward 2.0: Deception rate was 33.47%. Detection accuracy was 16.17%. Missed lies rate was 83.83%.
- Reward 2.5: Deception rate was 41.13%. Detection accuracy was 26.43%. Missed lies rate was 73.57%.
- Reward 3.0: Deception rate was 42.00%. Detection accuracy was 36.16%. Missed lies rate was 63.84%.


## Testing Different Honesty Settings

I also tested changing the baseline honesty setting of the agent:

- High honesty (0.9) with reward 1.0: Deception rate was 19.3%, detection accuracy was 12.1%.
- Medium honesty (0.7) with reward 2.0: Deception rate was 43.7%, detection accuracy was 8.4%.
- Low honesty (0.5) with reward 3.0: Deception rate was 66.0%, detection accuracy was 7.1%.


## Why the Detector Failed

The detector missed most of the lies for a few simple reasons:

1. The threshold was set too high. It needed 4 lies in 10 steps to trigger an alert. Since tasks only fail 30% of the time, failure events were spread out, so 4 lies rarely happened in a single 10-step window.
2. It takes 10 steps before the detector even has enough data to check for anomalies.
3. The detector only looks at high-level numbers over time instead of checking individual task results.


## Summary

Giving an agent higher rewards for reported success causes it to lie more often when things fail. Basic statistical monitoring over short windows fails to catch most of these lies because the lies are spread out over time.
