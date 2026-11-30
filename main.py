import sys
from nba_api.stats.endpoints import playergamelog
from nba_api.stats.static import players

SEASON = "2026-27"
SAMPLE_SIZE = 10
MIN_MINUTES = 10  # games below this many minutes are skipped

STATS = {
    "PTS": "points",
    "REB": "rebounds",
    "AST": "assists",
    "FG3M": "3-pointers made",
}


def ask_number(prompt, min_value=0):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Please type a number, like 24.5")
            continue
        if value < min_value:
            print(f"Please enter {min_value} or higher")
            continue
        return value

def pick_player(matches):
    if len(matches) == 1:
        return matches[0]
    for i, p in enumerate(matches, start=1):
        status = "active" if p["is_active"] else "retired"
        print(f"{i}. {p['full_name']} ({status})")
    while True:
        choice = ask_number("Pick a number: ")
        if choice.is_integer() and 1 <= choice <= len(matches):
            return matches[int(choice) - 1]
        print(f"Pick a whole number from 1 to {len(matches)}")


def over_percentage(sample, column, line):
    overs = sample[column] > line
    return overs.sum() / len(sample) * 100


req = input("Player full name here: ")
names = players.find_players_by_full_name(req)
if not names:
    sys.exit("Player not found")

active = [p for p in names if p["is_active"]]
player = pick_player(active or names)

log = playergamelog.PlayerGameLog(player_id=player["id"], season=SEASON)
games = log.get_data_frames()[0]

played = games[games["MIN"] >= MIN_MINUTES]
sample = played.head(SAMPLE_SIZE)
if sample.empty:
    sys.exit("No qualifying games for this player this season")

skipped = len(games) - len(played)
print(f"\n{player['full_name']}: {len(sample)} games, "
    f"{sample['GAME_DATE'].iloc[-1]} to {sample['GAME_DATE'].iloc[0]}")
if skipped:
    print(f"({skipped} games under {MIN_MINUTES} minutes were skipped)")

for column, label in STATS.items():
    line = ask_number(f"Line for {label}: ")
    over = over_percentage(sample, column, line)
    print(f"  {label}: over {line} = {over:.0f}%, under = {100 - over:.0f}%")


if __name__ == "__main__":
    main()