from pydantic import BaseModel

class Team(BaseModel):
    """
    Canonical representation of a sports team.
    """

    team_id: str
    team_name: str
    abbreviation: str
    league:str