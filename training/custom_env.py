import gymnasium as gym
import numpy as np


class RewardShapingLunarLander(gym.Wrapper):

    def step(self, action):

        observation, reward, terminated, truncated, info = self.env.step(action)

        # Extract state
        x = observation[0]
        y = observation[1]

        x_velocity = observation[2]
        y_velocity = observation[3]

        angle = observation[4]

        # --------------------------
        # CUSTOM REWARD SHAPING
        # --------------------------

        # Reward being close to center
        distance_penalty = abs(x) * 0.5

        # Penalize horizontal speed
        horizontal_speed_penalty = abs(x_velocity) * 0.5

        # Penalize fast falling
        vertical_speed_penalty = abs(y_velocity) * 0.5

        # Penalize being tilted
        angle_penalty = abs(angle) * 0.5

        # Combine penalties
        shaping_penalty = (
            distance_penalty
            + horizontal_speed_penalty
            + vertical_speed_penalty
            + angle_penalty
        )

        reward -= shaping_penalty

        # Bonus for successful landing
        if terminated:

            left_leg = observation[6]
            right_leg = observation[7]

            if left_leg and right_leg:
                reward += 100
            else:
                reward -= 100

        return observation, reward, terminated, truncated, info