from nba_api.stats.endpoints import playergamelog
from find_players import flagg_id, doncic_id

log = playergamelog.PlayerGameLog(player_id = flagg_id, season = "2025-26")
flagg_games = log.get_data_frames()[0]

print("games played: " + str(len(flagg_games)))
print(flagg_games[["GAME_DATE", "MATCHUP", "PTS", "REB", "AST"]].head())

flagg_ppg = flagg_games["PTS"].mean()
print("avg ppg: " + str(flagg_ppg))
