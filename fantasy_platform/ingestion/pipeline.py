from fantasy_platform.ingestion.generators.players import (
    generate_espn_players,
    generate_sleeper_players,
    generate_yahoo_players,
)
from fantasy_platform.transformations.player_normalizer import normalize_player
from fantasy_platform.transformations.team_normalizer import normalize_team
from fantasy_platform.ingestion.writers.json_writer import write_json

def run_player_ingestion():
    """
    Generate player data from all supported providers
    and persist the raw JSON files.
    """

    sources = {
        "espn": generate_espn_players,
        "sleeper": generate_sleeper_players,
        'yahoo': generate_yahoo_players,
    }

    for source_name, generator in sources.items():

        print(f'Generating {source_name.upper()} player data...')

        players = generator(10)

        output_path = f'data/raw/{source_name}/players.json'

        write_json(players, output_path)

        print(f'Saved {len(players)} players to {output_path}')

        normalized_players = [
            normalize_player(player, source_name)
            for player in players
        ]
        print("\nNormalized Players")

        for player in normalized_players:
            print(player)
        


from fantasy_platform.ingestion.generators.teams import(
    generate_espn_teams,
    generate_sleeper_teams,
    generate_yahoo_teams
)

def run_team_ingestion():
    """
    Generate team data from all supported providers
    and persist the raw JSON files.
    """

    sources = {
        "espn": generate_espn_teams,
        "sleeper": generate_sleeper_teams,
        "yahoo": generate_yahoo_teams
    }

    for source_name, generator in sources.items():

        print(f"Generating {source_name.upper()} team data.")

        teams = generator(10)

        output_path = f"data/raw/{source_name}/teams.json"

        write_json(teams, output_path)

        print(f"Saved {len(teams)} teams to {output_path}")

        normalized_teams = [
            normalize_team(team, source_name)
            for team in teams
        ]

        print("\nNormalized Teams")

        for team in normalized_teams:
            print(team)

if __name__ == '__main__':
    run_player_ingestion()
    run_team_ingestion()