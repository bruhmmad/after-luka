from nba_api.stats.endpoints import playergamelog
from find_players import flagg_id, doncic_id
import pandas as pd

def get_season(player_id, season):
    log = playergamelog.PlayerGameLog(player_id, season)
    games = log.get_data_frames()[0]
    return games

flagg_rookie = get_season(flagg_id, "2025-26")
doncic_rookie = get_season(doncic_id, "2018-19")

flagg_y2 = get_season(flagg_id, "2026-27")
flagg_games = pd.concat([flagg_rookie, flagg_y2])
flagg_games["GAME_DATE"] = pd.to_datetime(flagg_games["GAME_DATE"])
flagg_games = flagg_games.sort_values("GAME_DATE")

doncic_y2 = get_season(doncic_id, "2019-20")
doncic_games = pd.concat([doncic_rookie, doncic_y2])
doncic_games["GAME_DATE"] = pd.to_datetime(doncic_games["GAME_DATE"])
doncic_games = doncic_games.sort_values("GAME_DATE")

games_played = len(flagg_games)
print(games_played)
print(flagg_games["PTS"].mean())
print(doncic_games.head(games_played)["PTS"].mean())

flagg_games["PLAYER"] = "Cooper Flagg"
doncic_games["PLAYER"] = "Luka Doncic"

all_games = pd.concat([flagg_games, doncic_games])
all_games.to_csv("games.csv", index=False)

print(len(all_games))
