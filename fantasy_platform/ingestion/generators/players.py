from faker import Faker
import random


fake = Faker()


def generate_espn_players(num_players=10):
    """
    Generate synthetic ESPN-style player data.

    Simulates an external fantasy sports API.
    """

    positions = [
        "QB",
        "RB",
        "WR",
        "TE"
    ]

    players = []

    for i in range(num_players):

        player = {
            "athlete_id": str(i + 1),
            "displayName": fake.name(),
            "position": {
                "abbreviation": random.choice(positions)
            },
            "team": fake.word().upper()
        }

        players.append(player)

    return players

def generate_sleeper_players(num_players=10):
    """
    Generate synthetic Sleeper-style player data.
    """

    positions = [
        "QB",
        "RB",
        "WR",
        "TE"
    ]

    players = []

    for i in range(num_players):

        first_name = fake.first_name()
        last_name = fake.last_name()

        player = {
            "player_id": str(i + 1),
            "first_name": first_name,
            "last_name": last_name,
            "pos": random.choice(positions),
            "team": fake.word().upper()
        }

        players.append(player)

    return players

def generate_yahoo_players(num_players=10):
    """
    Generate synthetic Yahoo-style player data.
    """

    positions = [
        "QB",
        "RB",
        "WR",
        "TE"
    ]

    players = []

    for i in range(num_players):

        player = {
            "id": str(i + 1),
            "full_name": fake.name(),
            "eligible_positions": [
                random.choice(positions)
            ],
            "team_abbreviation": fake.word().upper()
        }

        players.append(player)

    return players