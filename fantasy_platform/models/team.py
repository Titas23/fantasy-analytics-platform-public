from pydantic import BaseModel

class Team(BaseModel):
    """
    Canonical representation of a sports team.
    """

    team_id: str
    team_name: str
    league: str
    conference: str | None = None
    division: str | None = None