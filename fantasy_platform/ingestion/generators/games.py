from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

def generate_espn_games(num_games=10):
    """
    Generate synthetic ESPN-style game data.

    Simulates an external fantasy sports API.
    """

    games = []

    season_start = datetime(2026, 9, 10)

    for i in range(num_games):

        week = random.randint(1, 18)

        week_start = season_start + timedelta(weeks=week - 1)

        game_day = random.choice([0, 3, 4])

        game_date = week_start + timedelta(days=game_day)

        homeTeamId = random.randint(1, 32)

        awayTeamID = random.randint(1, 32)

        while awayTeamID == homeTeamId:
            awayTeamID = random.randint(1, 32)
            
        game = {
            "id": str(i + 1),
            "season": 2026,
            "week": week,
            "date": game_date.strftime("%Y-%m-%d"),
            "homeTeamId": str(homeTeamId),
            "awayTeamId": str(awayTeamID),
            "league": "NFL",
        }

        games.append(game)

    return games

def generate_sleeper_games(num_games = 10):

    """
    Generate synthetic Sleeper-style game data.
    
    Simulates an external fantasy sports API.
    """  

    games = []
    
    season_start = datetime(2026, 9, 10)
    
    for i in range(num_games):
    
        week = random.randint(1, 18)
    
        week_start = season_start + timedelta(weeks=week - 1)
    
        game_day = random.choice([0, 3, 4])
    
        game_date = week_start + timedelta(days=game_day)
    
        homeTeamId = random.randint(1, 32)
    
        awayTeamID = random.randint(1, 32)
    
        while awayTeamID == homeTeamId:
            awayTeamID = random.randint(1, 32)
                
        game = { 
            "game_id": str( i + 1),
            "season": 2026,
            "week": week,
            "start_time": game_date.strftime("%Y-%m-%d"),
            "home_team": str(homeTeamId),
            "away_team": str(awayTeamID),
            "league": "NFL",
        }

        games.append(game)

    return games

def generate_yahoo_games(num_games = 10):
    """
    Generate synthetic Yahoo-style game data.

    Simulates an external fantasy sports API.
    """

    games = []

    season_start = datetime(2026, 9, 10)
        
    for i in range(num_games):
        
        week = random.randint(1, 18)
    
        week_start = season_start + timedelta(weeks=week - 1)
    
        game_day = random.choice([0, 3, 4])
    
        game_date = week_start + timedelta(days=game_day)
    
        homeTeamId = random.randint(1, 32)
    
        awayTeamID = random.randint(1, 32)
    
        while awayTeamID == homeTeamId:
            awayTeamID = random.randint(1, 32)
                
        game = { 
            "game_key": str( i + 1),
            "season": 2026,
            "week": week,
            "game_time": game_date.strftime("%Y-%m-%d"),
            "home_team_key": str(homeTeamId),
            "away_team_key": str(awayTeamID),
            "league": "NFL",
        }

        games.append(game)
    
    return games