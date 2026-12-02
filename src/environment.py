
import gymnasium as gym

from config import ENV_NAME


def make_environment(render=False):

    render_mode = "human" if render else None

    return gym.make(
        ENV_NAME,
        render_mode=render_mode
    )
