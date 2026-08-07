from fantasy_platform.models.player import Player


def normalize_espn_player(player: dict) -> Player:
    """
    Convert an ESPN player record into the
    platform's canonical Player model.
    """

    return Player(
        player_id=player.get("athlete_id"),
        player_name=player.get("displayName"),
        position=player.get("position", {}).get("abbreviation"),
        team_id=player.get("team"),
        league="NFL"
    )

def normalize_sleeper_player(player:dict):
    """
    Convert SLEEPER player record into the 
    platform's canonical Player model.
    """

    return Player(
        player_id=player.get("player_id"),
        player_name=f"{player.get('first_name')} {player.get('last_name')}",
        position=player.get("pos"),
        team_id=player.get("team"),
        league="NFL"
)

def normalize_yahoo_player(player:dict):
    """
    Conver YAHOO player record into the 
    platform's canonical Player model.
    """

    return Player(
        player_id=player.get('id'),
        player_name=player.get('full_name'),
        position=player.get("eligible_positions")[0],
        team_id=player.get('team_abbreviation'),
        league='NFL',
    )

def normalize_player(player: dict, source: str) -> Player:

    normalizers = {
        'espn': normalize_espn_player,
        'sleeper': normalize_sleeper_player,
        'yahoo': normalize_yahoo_player
    }

    if source not in normalizers:
        raise ValueError(f'Unsupported source: {source}')

    return normalizers[source](player)