from faker import Faker
import random

fake = Faker()

def generate_espn_teams(num_teams=10):
    """
    Generate synthetic ESPN style team data.

    Simulate an external fantasy sports API.
    """

    teams = []

    for i in range(num_teams):

        team = {
            "id": str(i + 1),
            "displayName": fake.company(),
            "abbreviation": fake.lexify(text="???").upper(),
        }

        teams.append(team)

    return teams

def generate_sleeper_teams(num_teams=10):
    """
    Generate synthetic Sleeper style team data.

    Simulate an external fantasy sport API.
    """

    teams = []

    for i in range(num_teams):

        team = {
            "team_id": str(i + 1),
            "name": fake.company(),
            "abbr": fake.lexify(text="???").upper(),
        }

        teams.append(team)
    return teams

def generate_yahoo_teams(num_teams=10):
    """
    Generate synthetic Yahoo style team data.
    
    Simulate an external fantasy sport API.
    """

    teams = []

    for i in range(num_teams):

        team = {
            "team_key": str(i + 1),
            "name": fake.company(),
            "team_abbr": fake.lexify(text="???").upper(),
        }

        teams.append(team)

    return teams
