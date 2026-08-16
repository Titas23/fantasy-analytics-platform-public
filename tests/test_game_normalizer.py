from fantasy_platform.transformations.game_normalizer import(
    normalize_espn_game,
    normalize_yahoo_game,
    normalize_sleeper_game
)

def test_normalize_espn_game():
    game = {
        "id": "1",
        "season": 2026,
        "week": 1,
        "date": "2026-09-13",
        "homeTeamId": "10",
        "awayTeamId": "20",
        "league": "NFL",
    }

    result = normalize_espn_game(game)

    assert result.game_id == "1"
    assert result.season == 2026
    assert result.week == 1
    assert result.game_date == "2026-09-13"
    assert result.home_team_id == "10"
    assert result.away_team_id == "20"
    assert result.league == "NFL"

def test_normalize_sleeper_game():
    game = {
        "game_id": "1",
        "season": 2026,
        "week": 1,
        "start_time": "2026-09-13",
        "home_team": "10",
        "away_team": "20",
        "league": "NFL",
    }

    result = normalize_sleeper_game(game)

    assert result.game_id == "1"
    assert result.season == 2026
    assert result.week == 1
    assert result.game_date == "2026-09-13"
    assert result.home_team_id == "10"
    assert result.away_team_id == "20"
    assert result.league == "NFL"

def test_normalize_yahoo_game():
    game = {
        "game_key": "1",
        "season": 2026,
        "week": 1,
        "game_time": "2026-09-13",
        "home_team_key": "10",
        "away_team_key": "20",
        "league": "NFL",
    }

    result = normalize_yahoo_game(game)

    assert result.game_id == "1"
    assert result.season == 2026
    assert result.week == 1
    assert result.game_date == "2026-09-13"
    assert result.home_team_id == "10"
    assert result.away_team_id == "20"
    assert result.league == "NFL"