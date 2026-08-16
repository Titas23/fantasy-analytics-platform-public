from fantasy_platform.ingestion.generators.players import (
    generate_espn_players,
    generate_sleeper_players,
    generate_yahoo_players,
)
from fantasy_platform.ingestion.generators.teams import(
    generate_espn_teams,
    generate_sleeper_teams,
    generate_yahoo_teams
)
from fantasy_platform.ingestion.generators.games import (
    generate_espn_games,
    generate_sleeper_games,
    generate_yahoo_games,
)

from fantasy_platform.transformations.player_normalizer import normalize_player
from fantasy_platform.transformations.team_normalizer import normalize_team
from fantasy_platform.transformations.game_normalizer import normalize_game
from fantasy_platform.ingestion.writers.json_writer import write_json

player_sources = {
    "espn": generate_espn_players,
    "sleeper": generate_sleeper_players,
    "yahoo": generate_yahoo_players,
}

team_sources = {
    "espn": generate_espn_teams,
    "sleeper": generate_sleeper_teams,
    "yahoo": generate_yahoo_teams,
}

game_sources = {
    "espn": generate_espn_games,
    "sleeper": generate_sleeper_games,
    "yahoo": generate_yahoo_games,
}

def run_ingestion(sources, normalizer, output_filename):
    for source_name, generator in sources.items():

        records = generator(10)

        output_path = f"data/raw/{source_name}/{output_filename}"

        write_json(records, output_path)

        normalized_records = [
            normalizer(record, source_name)
            for record in records
        ]

        for record in normalized_records:
            print(record)

def run_player_ingestion():
   run_ingestion(
       player_sources,
       normalize_player,
       "players.json"
   )

def run_team_ingestion():
    run_ingestion(
        team_sources,
        normalize_team,
        "teams.json"
    )

def run_game_ingestion():
    run_ingestion(
        game_sources,
        normalize_game,
        "games.json"
    )

if __name__ == '__main__':
    run_player_ingestion()
    run_team_ingestion()
    run_game_ingestion()