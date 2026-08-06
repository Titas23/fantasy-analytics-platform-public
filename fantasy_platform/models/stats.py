from pydantic import BaseModel

class PlayerStats(BaseModel):
    """
    Canonical representation of player performance in a game.
    """

    stat_id: str

    player_id: str
    game_id: str

    league: str
    season: str

    fantasy_points: float

    metrics: dict[str, float] = {}