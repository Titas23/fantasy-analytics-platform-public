from pydantic import BaseModel

class Game(BaseModel):
    """
    Canonical representation of a game.
    """

    game_id: str
    season: int
    week: int
    game_date: str
    home_team_id: str
    away_team_id: str
    league: str