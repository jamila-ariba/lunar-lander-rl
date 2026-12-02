
import pandas as pd
import matplotlib.pyplot as plt

from config import (
    EVALUATION_CSV,
    EVALUATION_REWARDS,
    REWARD_DISTRIBUTION,
    LANDING_DISTRIBUTION
)


def generate_plots():

    df = pd.read_csv(EVALUATION_CSV)

    
    # 1. Episode rewards with moving average
    plt.figure(figsize=(10, 5))

    plt.plot(
        df["episode"],
        df["reward"],
        marker="o",
        alpha=0.65,
        label="Episode reward"
    )

    plt.plot(
        df["episode"],
        df["reward"].rolling(window=5, min_periods=1).mean(),
        linewidth=2.5,
        label="5-episode moving average"
    )

    plt.axhline(
        df["reward"].mean(),
        linestyle="--",
        label=f"Mean reward: {df['reward'].mean():.2f}"
    )

    plt.xlabel("Episode")
    plt.ylabel("Total Reward")
    plt.title("PPO Agent Evaluation Rewards")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(EVALUATION_REWARDS, dpi=300)
    plt.close()


    # 2. Reward distribution
    plt.figure(figsize=(8, 5))

    plt.hist(
        df["reward"],
        bins=min(8, len(df)),
        edgecolor="black",
        alpha=0.8
    )

    plt.axvline(
        df["reward"].mean(),
        linestyle="--",
        linewidth=2,
        label=f"Mean: {df['reward'].mean():.2f}"
    )

    plt.axvline(
        df["reward"].median(),
        linestyle=":",
        linewidth=2,
        label=f"Median: {df['reward'].median():.2f}"
    )

    plt.xlabel("Episode Reward")
    plt.ylabel("Number of Episodes")
    plt.title("Distribution of Evaluation Rewards")
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(REWARD_DISTRIBUTION, dpi=300)
    plt.close()


    # 3. Landing position distribution
    plt.figure(figsize=(10, 5))

    both_legs = df["left_leg"] & df["right_leg"]

    plt.axhspan(
        -0.25, 0.25,
        alpha=0.15,
        label="Target landing zone"
    )

    plt.axhline(
        0,
        linestyle="--",
        linewidth=1.5,
        label="Landing center"
    )

    plt.scatter(
        df.loc[~both_legs, "episode"],
        df.loc[~both_legs, "x"],
        marker="x",
        s=70,
        label="Both legs not in contact"
    )

    plt.scatter(
        df.loc[both_legs, "episode"],
        df.loc[both_legs, "x"],
        marker="o",
        s=70,
        label="Both legs in contact"
    )

    plt.xlabel("Episode")
    plt.ylabel("Final Horizontal Position (normalized)")
    plt.title("Landing Position and Accuracy")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(LANDING_DISTRIBUTION, dpi=300)
    plt.close()


    print("All visualizations generated.")


if __name__ == "__main__":
    generate_plots()
