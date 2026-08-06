from datetime import date

from pydantic import BaseModel

class Game(BaseModel):
    """
    Canonical representationn of a sporting event
    """

    game_id: str
    league: str
    game_date: date

    home_team_id: str
    away_team_id: str

    season: int