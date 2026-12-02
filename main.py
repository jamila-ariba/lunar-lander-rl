
import argparse

from src.evaluate import evaluate_agent
from src.evaluate import watch_rocket
from src.visualization import generate_plots


def main():

    parser = argparse.ArgumentParser(
        description="Lunar Lander AI"
    )

    parser.add_argument(
        "command",
        choices=["evaluate", "watch", "plots"]
    )

    args = parser.parse_args()

    if args.command == "evaluate":
        evaluate_agent(render=False)

    elif args.command == "watch":
        watch_rocket(episodes=7)

    elif args.command == "plots":
        generate_plots()


if __name__ == "__main__":
    main()
