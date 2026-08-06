from pydantic import BaseModel


class Player(BaseModel):
    """
    Canonical representation of a sports player.
    """

    player_id: str
    player_name: str
    position: str
    team_id: str
    league: str