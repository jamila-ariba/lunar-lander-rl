
# Lunar Lander AI — Precision Autonomous Landing

An autonomous lunar landing agent developed using **Deep Reinforcement Learning (PPO)**, custom reward shaping, and performance evaluation.

The project aims to teach a simulated spacecraft to achieve stable and accurate landings near the center of a designated landing zone.

## Overview

This project explores autonomous control using Reinforcement Learning in Gymnasium's `LunarLander-v3` environment.

A Proximal Policy Optimization (PPO) agent learns to control the lander's thrusters through interactions with a physics-based simulation. Custom reward shaping is introduced to encourage center-focused landings, reduce drift, improve stability, and promote controlled touchdown behavior.

The project includes model training, evaluation across multiple episodes, result analysis, and custom rocket visualization.

## Demo

### Random Agent vs Trained Agent

| Random Agent | Trained Agent |
|---|---|
| Random actions | PPO learned policy |
| No learned strategy | Autonomous control |
| Unstable behavior | Learned landing behavior |

| Random Policy (Baseline) | Trained Agent |
|---|---|
| <img src="assets/demos/random_policy.gif" width="380"> | <img src="assets/demos/trained_ppo.gif" width="380"> |

## Features

- Autonomous lunar landing
- Deep Reinforcement Learning using PPO
- Custom reward shaping for precision landing
- Continued training from previous checkpoints
- Multi-episode agent evaluation
- Landing position and reward analysis
- Evaluation data export to CSV
- Performance visualization and plots
- Custom rocket rendering using Pygame

## Reinforcement Learning

### PPO — Proximal Policy Optimization

The agent is trained using PPO, a policy-gradient algorithm that iteratively improves its control policy through interaction with the simulation.

The policy learns to map observations of the lander's state to actions controlling its thrusters.

### Reward Shaping

A custom reward-shaping strategy supplements the environment's original reward to encourage:

- Minimizing distance from the landing zone center
- Reducing horizontal drift
- Controlling descent velocity
- Maintaining stable orientation
- Minimizing angular velocity
- Achieving centered touchdown
- Contact with both landing legs

### Training Workflow

1. Train an initial PPO agent.
2. Evaluate its landing behavior across multiple episodes.
3. Identify weaknesses, such as off-center landings and unstable approaches.
4. Modify the reward-shaping strategy to target those weaknesses.
5. Continue training from the existing checkpoint.
6. Evaluate the updated policy and analyze the results.

## Evaluation Results

The trained agent was evaluated over **20 episodes**.

| Metric | Result |
|---|---:|
| Evaluation episodes | 20 |
| Mean episode reward | 183.81 |
| Median episode reward | 203.29 |
| Best episode reward | 235.48 |
| Both landing legs contact | 90% (18/20) |
| Landing within ±0.12 | 65% (13/20) |
| Landing within ±0.25 | 85% (17/20) |
| Mean absolute landing offset | 0.142 |

### Landing Precision

Landing precision is measured using the lander's horizontal position relative to the center of the landing zone.

- **±0.12:** Strict center-landing tolerance
- **±0.25:** Wider landing accuracy tolerance

These thresholds are project-defined evaluation criteria.

The evaluation shows that the agent achieves two-leg contact in most episodes and lands within the wider center tolerance in 85% of recorded episodes, while some episodes still demonstrate off-center landings.

### Performance Visualizations
### Performance Visualizations

<p align="center">
  <img src="results/evaluation_rewards.png" width="350">
  <img src="results/landing_distribution.png" width="350">
</p>

<p align="center">
  <img src="results/reward_distribution.png" width="350">
</p>

## Technologies

- Python
- Gymnasium
- Stable-Baselines3
- PPO
- PyTorch
- NumPy
- Matplotlib
- Pandas
- Box2D
- Pygame

## Project Structure

```text
lunar-lander-rl/
├── assets/                 
├── logs/                   # Training logs
├── models/                 # Trained PPO checkpoints
├── results/                 # Evaluation records and plots
├── src/
│   ├── environment.py
│   ├── evaluate.py
│   ├── visualization.py
│   └── rocket_draw.py
├── training/
│   ├── custom_env.py
│   ├── custom_env1.py
│   ├── train.py
│   └── train_shaped.py
├── main.py
├── config.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/jamila-ariba/lunar-lander-rl.git
cd lunar-lander-rl
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Evaluate the agent

```bash
python main.py evaluate
```

### Watch the trained agent

```bash
python main.py watch
```

### Generate performance plots

```bash
python main.py plots
```

## Model

The project uses trained PPO checkpoints for autonomous inference.

Model checkpoints are stored in the `models/` directory. Training scripts support training and continued training experiments.

## Future Improvements

- Compare standard PPO with different reward-shaping strategies.
- Extend evaluation across 100+ episodes and multiple seeds.
- Improve landing precision and consistency.
- Analyze landing trajectories and fuel consumption.
- Test robustness under different initial conditions and disturbances.
- Investigate reward hacking and reward function design.
- Explore curriculum learning and domain randomization.
- Compare PPO with other RL algorithms, such as SAC.

## Author

**Jamila ARIBA**

Data & Software Engineering | AI | Software Engineering

[LinkedIn](https://www.linkedin.com/in/jamila-ariba-98b14823a/)
