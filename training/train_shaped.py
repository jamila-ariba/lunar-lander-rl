import gymnasium as gym
from stable_baselines3 import PPO
import os

from training.custom_env1 import CenterFocusedLunarLander

os.makedirs("models", exist_ok=True)
os.makedirs("logs", exist_ok=True)

base_env = gym.make("LunarLander-v3")
env = CenterFocusedLunarLander(base_env)

model = PPO.load(
    "models/lunar_lander_center_focused_v2",
    env=env
)

print("Continuing training from existing model...")

# Train for 400,000 additional steps
model.learn(
    total_timesteps=400_000,
    reset_num_timesteps=False,
    progress_bar=True
)

# Save the improved model
model.save("models/lunar_lander_center_focused_v3")

print("New model saved!")

env.close()