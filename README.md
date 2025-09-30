# Connect Four AI – Strategy & Reinforcement Learning Showcase

##  Business-Relevant Question

*How can AI agents learn to make strategic decisions under uncertainty, balancing short-term gains with long-term rewards?*

The **Connect Four game** provides a practical environment to explore this question. The grid-based strategy game simulates **real-world business decision-making problems** where companies must:

* Anticipate competitors’ moves,
* Optimize limited resources, and
* Balance quick wins with long-term positioning.

---

##  Business Model Relevance

This project highlights **AI strategy frameworks** that can be applied across industries:

* **Retail & E-commerce** → Pricing strategies, recommendation systems
* **Finance & Trading** → Portfolio balancing, risk management
* **Operations & Logistics** → Scheduling, routing, resource allocation
* **Marketing** → Campaign optimization, customer churn prevention

By modeling **competitive play**, the AI agents reflect how businesses strategize against rivals and adapt in dynamic environments.

---

##  Project Overview (Tech Perspective)

This project builds a complete Connect Four environment with multiple intelligent agents:

* **Random Agent** – Baseline, no strategy
* **Rule-Based Agent** – Hard-coded heuristics (block, win, center preference)
* **Minimax Agent** – Game tree search with alpha-beta pruning
* **Reinforcement Learning Agent** – Deep Q-Network (DQN) that learns by experience

Includes a **Tkinter GUI** for interactive play:

* Human vs AI (choose difficulty)
* AI vs AI simulations
* Visual feedback for wins, draws, and moves

---

##  Key Metrics & Analysis

We measure AI performance across:

* **Win Rate** → Against random, rule-based, and minimax opponents
* **Decision Depth** → How far ahead the agent “thinks”
* **Learning Curve** → RL agent’s improvement over training episodes
* **Move Efficiency** → Average moves to win vs. lose

**Insights:**

* Rule-based strategies dominate random play but fail against minimax.
* Minimax is strong but computationally expensive at high depths.
* RL agents gradually discover optimal openings (e.g., center control).

---

##  Recommendations & Next Steps

1. **Benchmark RL agents** across larger training sets → identify convergence points.
2. **Hybrid agents** → combine rules + RL for faster learning.
3. **Business translation** → simulate Connect Four strategies in domains like pricing wars or supply chain disruptions.
4. **Metrics dashboards** → extend project with win-rate tracking, visual analytics.

---

### Play Modes

* Human vs Random
* Human vs Rule-Based
* Human vs Minimax
* Human vs Reinforcement Learning

---

##  Tech Stack

* **Python** (NumPy, Tkinter)
* **PyTorch** (Reinforcement Learning agent)
* **Algorithms**: Minimax with Alpha-Beta, Deep Q-Learning

---

##  Business Impact

By abstracting strategy games into **decision-making frameworks**, this project shows how businesses can:

* Reduce reliance on guesswork
* Anticipate competitor actions
* Scale decision-making with AI

This makes Connect Four more than a game: it’s a **sandbox for AI-driven strategy exploration**.

---
