import json
import random
from pathlib import Path


DATA_FOLDER = Path(__file__).parent / "Data"


def load_data(filename):
    with open(DATA_FOLDER / filename, "r", encoding="utf-8") as file:
        return json.load(file)


def save_data(filename, data):
    with open(DATA_FOLDER / filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def get_tip(section="general"):
    tips = load_data("FinancialTips.json")

    section_tips = tips.get(section, tips["general"])

    return random.choice(section_tips)