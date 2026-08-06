from faker import Faker
import random
import json
from pathlib import Path

fake = Faker()

def generate_players(count: int = 10):
    """
    Generate synthetic player records.
    """

    positions = [
        "QB",
        "RB",
        "WR",
        "TE",
        "PG",
        "SG",
        "F",
    ]

    players = []

    for i in range(count):
        player = {
            "player_id": str(i + 1),
            "name": fake.name(),
            "position": random.choice(positions),
            "team": fake.lexify(text="???").upper(),
        }

        players.append(player)
    return players

def save_json(data, filepath):
    """
    Save generated data as JSON.
    """

    path = Path(filepath)

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(path, "w") as file:
        json.dump(
            data,
            file,
            indent=4
        )