from nba_api.stats.static import players

flagg = players.find_players_by_full_name("Cooper Flagg")

doncic = players.find_players_by_full_name("Luka Doncic")

flagg_id = flagg[0]["id"]
doncic_id = doncic[0]["id"]

if __name__ == "__main__":
    print(flagg_id)
    print(doncic_id)