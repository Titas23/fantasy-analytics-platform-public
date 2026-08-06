from fantasy_platform.ingestion.generators.players import (
    generate_espn_players,
    generate_sleeper_players,
    generate_yahoo_players
)

from fantasy_platform.ingestion.writers.json_writer import write_json


espn_players = generate_espn_players(10)
sleeper_players = generate_sleeper_players(10)
yahoo_players = generate_yahoo_players(10)


write_json(
    espn_players,
    "data/raw/espn/players.json"
)

write_json(
    sleeper_players,
    "data/raw/sleeper/players.json"
)

write_json(
    yahoo_players,
    "data/raw/yahoo/players.json"
)


print("Raw player data generated successfully")