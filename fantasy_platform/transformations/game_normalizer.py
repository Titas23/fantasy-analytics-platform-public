from fantasy_platform.models.game import Game

def normalize_espn_game(game: dict) -> Game:
    """
    Convert an ESPN game record into the platform's
    canonical Game model.
    """

    return Game(
        game_id=game.get("id"),
        season=game.get("season"),
        week=game.get("week"),
        game_date=game.get("date"),
        home_team_id=game.get("homeTeamId"),
        away_team_id=game.get("awayTeamId"),
        league=game.get("league")
    )

def normalize_sleeper_game(game: dict) -> Game:
    """
    Convert an Yahoo game record into the platform's
    canonical Game model.
    """

    return Game(
        game_id=game.get("game_id"),
        season=game.get("season"),
        week=game.get("week"),
        game_date=game.get("start_time"),
        home_team_id=game.get("home_team"),
        away_team_id=game.get("away_team"),
        league=game.get("league")
    )

def normalize_yahoo_game(game: dict) -> Game:
    """
    Convert an Yahoo game record into the platform's
    canonical Game model.
    """

    return Game(
        game_id=game.get("game_key"),
        season=game.get("season"),
        week=game.get("week"),
        game_date=game.get("game_time"),
        home_team_id=game.get("home_team_key"),
        away_team_id=game.get("away_team_key"),
        league=game.get("league")
    )
def normalize_game(game: dict, source: str) -> Game:
    normalizers = {
        "espn": normalize_espn_game,
        "sleeper": normalize_sleeper_game,
        "yahoo": normalize_yahoo_game
    }

    if source not in normalizers:
        raise ValueError(f"Unsupported source{source}")
    return normalizers[source](game)