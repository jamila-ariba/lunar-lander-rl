
import gymnasium as gym
import pygame

from src.rocket_draw import draw_rocket


def watch_random_agent(episodes=7):

    env = gym.make(
        "LunarLander-v3",
        render_mode="rgb_array"
    )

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

            
            action = env.action_space.sample()

            observation, reward, terminated, truncated, info = (
                env.step(action)
            )

            
            frame = env.render()

            frame_surface = pygame.surfarray.make_surface(
                frame.swapaxes(0, 1)
            )

            if screen is None:
                screen = pygame.display.set_mode(
                    frame_surface.get_size()
                )

            screen.blit(frame_surface, (0, 0))

            
            width, height = frame_surface.get_size()

            rocket_x = int(
                observation[0] * (width / 2) + width / 2
            )

            rocket_y = int(
                height - (observation[1] * (height / 2) + 118)
            )

            rocket_y -= 12

            
            main_thrust = (int(action) == 2)

            draw_rocket(
                screen,
                (rocket_x, rocket_y),
                -observation[4],
                main_thrust
            )

            pygame.display.flip()
            clock.tick(60)

        print(f"Finished random attempt {episode + 1}/{episodes}")

        if not running:
            break

    env.close()
    pygame.quit()


if __name__ == "__main__":
    watch_random_agent(episodes=7)
