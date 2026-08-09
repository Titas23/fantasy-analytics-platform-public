from fantasy_platform.models.team import Team

def normalize_espn_team(team: dict) -> Team:
    """
    Convert an ESPN team record into the 
    platform's canonical Team model.
    """

    return Team(
        team_id=team.get("id"),
        team_name=team.get("displayName"),
        abbreviation=team.get("abbreviation"),
        league="NFL"
    )

def normalize_sleeper_team(team: dict) -> Team:
    """
    Convert an Sleeper team record into the 
    platform's canonical Team model.
    """

    return Team(
        team_id=team.get("team_id"),
        team_name=team.get("name"),
        abbreviation=team.get("abbr"),
        league="NFL"
    )

def normalize_yahoo_team(team: dict) -> Team:
    """
     Convert an Yahoo team record into the 
    platform's canonical Team model.
    """

    return Team(
        team_id=team.get("team_key"),
        team_name=team.get("name"),
        abbreviation=team.get("team_abbr"),
        league="NFL"
    )
def normalize_team(team: dict, source: str) -> Team:
    normalizers = {
        "espn": normalize_espn_team,
        "yahoo": normalize_yahoo_team,
        "sleeper": normalize_sleeper_team
    }

    if source not in normalizers:
        raise ValueError(f"Unsupported source: {source}.")

    return normalizers[source](team) 
