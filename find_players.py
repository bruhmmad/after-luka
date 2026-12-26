from nba_api.stats.static import players

flagg = players.find_players_by_full_name("Cooper Flagg")
print(flagg)

doncic = players.find_players_by_full_name("Luka Doncic")
print(doncic)

flagg_id = flagg[0]["id"]
doncic_id = doncic[0]["id"]
print(flagg_id)