
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent

MODELS_DIR = ROOT_DIR / "models"
ASSETS_DIR = ROOT_DIR / "assets"
RESULTS_DIR = ROOT_DIR / "results"
LOGS_DIR = ROOT_DIR / "logs"

for folder in [MODELS_DIR, ASSETS_DIR, RESULTS_DIR, LOGS_DIR]:
    folder.mkdir(exist_ok=True)

ENV_NAME = "LunarLander-v3"

FINAL_MODEL = MODELS_DIR / "lunar_lander_center_focused_v3.zip"

EVAL_EPISODES = 20

EVALUATION_CSV = RESULTS_DIR / "evaluation.csv"

EVALUATION_REWARDS = RESULTS_DIR / "evaluation_rewards.png"
REWARD_DISTRIBUTION = RESULTS_DIR / "reward_distribution.png"
LANDING_DISTRIBUTION = RESULTS_DIR / "landing_distribution.png"

ROCKET_IMAGE = ASSETS_DIR / "rocket.png"
FLAME_IMAGE = ASSETS_DIR / "flame.png"
