import sys
from nba_api.stats.endpoints import playergamelog
from nba_api.stats.static import players

req = input("Player full name here: ")
names = players.find_players_by_full_name(req)
if not names:
    sys.exit("Player not found")
log = playergamelog.PlayerGameLog(player_id=names[0]['id'], season="2026-27")

lists = log.get_data_frames()
initial = lists[0]

print(initial['PTS'].head(10))
print(initial['PTS'].head(10) > 24.5)