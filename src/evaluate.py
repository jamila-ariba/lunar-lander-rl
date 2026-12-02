
import csv
import pygame
import gymnasium as gym
from src.rocket_draw import draw_rocket
from stable_baselines3 import PPO

from config import FINAL_MODEL, EVAL_EPISODES, EVALUATION_CSV
from src.environment import make_environment


def evaluate_agent(render=False, episodes=EVAL_EPISODES):

    env = make_environment(render=render)

    model = PPO.load(str(FINAL_MODEL))

    results = []

    for episode in range(episodes):

        observation, info = env.reset()

        total_reward = 0
        terminated = False
        truncated = False

        while not (terminated or truncated):

            action, _ = model.predict(
                observation,
                deterministic=True
            )

            observation, reward, terminated, truncated, info = (
                env.step(action)
            )

            total_reward += reward

        result = {
            "episode": episode + 1,
            "reward": total_reward,
            "x": float(observation[0]),
            "y": float(observation[1]),
            "vx": float(observation[2]),
            "vy": float(observation[3]),
            "angle": float(observation[4]),
            "left_leg": bool(observation[6]),
            "right_leg": bool(observation[7]),
        }

        results.append(result)

        print(
            f"Episode {episode + 1}: "
            f"Reward={total_reward:.2f}, "
            f"X={observation[0]:.3f}"
        )

    env.close()

    with open(EVALUATION_CSV, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to {EVALUATION_CSV}")

    return results

def watch_rocket(episodes=7):

    env = gym.make(
        "LunarLander-v3",
        render_mode="rgb_array"
    )

    model = PPO.load(str(FINAL_MODEL))

    pygame.init()

    clock = pygame.time.Clock()

    screen = None
    running = True

    for episode in range(episodes):

        observation, info = env.reset()

        terminated = False
        truncated = False

        while running and not (terminated or truncated):

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            action, _ = model.predict(
                observation,
                deterministic=True
            )

            observation, reward, terminated, truncated, info = (
                env.step(action)
            )

            # Get Gymnasium's rendered image
            frame = env.render()
            frame_surface = pygame.surfarray.make_surface(
                frame.swapaxes(0, 1)
            )

            if screen is None:
                screen = pygame.display.set_mode(
                    frame_surface.get_size()
                )

            screen.blit(frame_surface, (0, 0))

            width, height = frame_surface.get_size()   # should be 600×400

            rocket_x = int(observation[0] * (width / 2) + width / 2)
            rocket_y = int(height - (observation[1] * (height / 2) + 118))

            
            rocket_y -= 12

            main_thrust = (int(action) == 2)
            draw_rocket(screen, (rocket_x, rocket_y), -observation[4], main_thrust)

            pygame.display.flip()
            clock.tick(60)

        print(f"Finished attempt {episode + 1}/{episodes}")

        if not running:
            break

    env.close()
    pygame.quit()

if __name__ == "__main__":
    evaluate_agent()
