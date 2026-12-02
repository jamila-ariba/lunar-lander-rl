import gymnasium as gym


class CenterFocusedLunarLander(gym.Wrapper):

    def step(self, action):

        observation, reward, terminated, truncated, info = (
            self.env.step(action)
        )

        x = observation[0]
        y_velocity = observation[3]
        angle = observation[4]
        x_velocity = observation[2]
        angular_velocity = observation[5]

        # ------------------------------------
        # Continuous reward shaping
        # ------------------------------------

        # Encourage center alignment
        reward -= abs(x) * 0.35

        # Reduce horizontal drift
        reward -= abs(x_velocity) * 0.25

        # Encourage controlled descent
        reward -= abs(y_velocity) * 0.20

        # Encourage upright orientation
        reward -= abs(angle) * 0.15

        # Reduce excessive rotation
        reward -= abs(angular_velocity) * 0.10

        # ------------------------------------
        # Touchdown reward
        # ------------------------------------

        if terminated:

            left_leg = bool(observation[6])
            right_leg = bool(observation[7])

            if left_leg and right_leg:

                if abs(x) < 0.12:
                    reward += 80

                elif abs(x) < 0.25:
                    reward += 30

                else:
                    reward -= 40

            else:
                reward -= 20

        return observation, reward, terminated, truncated, info