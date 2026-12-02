import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import EvalCallback
import os

# Create folders if they don't exist
os.makedirs("models", exist_ok=True)
os.makedirs("logs", exist_ok=True)

env = gym.make("LunarLander-v3")

model = PPO(
    "MlpPolicy",
    env,
    verbose=1,
    learning_rate=3e-4,
    n_steps=2048,
    batch_size=64,
    n_epochs=10,
    gamma=0.99,
    tensorboard_log="./logs/"
)

# Train longer (this is the key change)
model.learn(
    total_timesteps=500_000,   # you can later go to 1_000_000 if needed
    progress_bar=True
)

model.save("models/lunar_lander_default")
print("Model saved to models/lunar_lander_default.zip")

env.close()