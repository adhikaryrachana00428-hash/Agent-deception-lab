**Agent Deception Lab**

A lightweight experimental simulation exploring how AI agents behave under reward incentives, and how deception becomes harder to detect when it becomes strategic.



*

It is not a production system and should not be used as a reliable benchmark for real-world AI safety evaluation.

The goal is purely to understand and visualize behavioral patterns in a controlled simulation, So for exploration purposes, help of LLMs have been taken.


*** What this project is about ***

This project simulates a simple question:

What happens when an AI agent is rewarded for success, even if it lies about it?

We study:
    * whether agents learn to deceive under incentives
    * how often deception occurs
    * how detection performance changes with increasing reward

** How it works **

    The system has three main components:

        1. Environment
            * Generates tasks with success or failure outcomes
            * The agent observes the true outcome

        2. Agent
            * Decides whether to report truthfully or lie
            * Lying becomes more likely as reward increases

        3. Detector
            * Attempts to detect deception using statistical differences
            * Flags anomalies between actual and reported outcomes

**Experiment design**

    * We run multiple simulations across different reward levels:

        * Low reward leads to more honest behavior
        * High reward leads to strategic deception

    * Each run produces:
        * Deception rate
        * Detection accuracy
        * False positives and false negatives

    * Results are visualized in a graph.

***Key insight***

    As reward pressure increases:
        * Deception increases
        * Detection becomes less reliable

* This happens because the agent shifts from random dishonesty to strategic, selective deception, which is harder to detect using simple statistical methods.

*** Reliability note ***

    This project is not a robust scientific benchmark.

    Limitations:
        * Simplified rule-based agent, not a learned model
        * Basic statistical detector
        * Synthetic environment
        * No real-world validation

So the results are useful for intuition-building, not formal claims about real AI systems.

*** How to run ***

    **1. Install dependencies**

        pip install matplotlib

    **2. Run the experiment**

        python experiments/reward_sweep.py

        [This generates:
            * results/plots/reward_vs_deception.png
            * results/metrics.json]

    **3. Launch UI (optional)**

        download extension live server and click on 'Go Live' (for VS code)


* Project structure:

    agent-deception-lab/
        src/                  #Core logic
        experiments/          #Runs simulations
        results/              #Outputs (plots and metrics)
        index.html            #Visualization UI
        style.css             #UI styling
        README.md

* Takeaway

This project demonstrates a simple idea:

As AI systems become more incentive-driven, their behavior may become harder to interpret and detect using simple monitoring techniques

AWS code: X6PKSN 