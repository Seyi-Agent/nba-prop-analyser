# NBA Prop Analyzer

A Python tool that estimates how often an NBA player has gone over or under a betting line, based on their recent games. You enter the line, so it works with any bookmaker.

> **Status:** early development. The core hit-rate calculation works. Game finder, scheduling, and team selection are planned.

## What it does today

- Looks up any NBA player by name (with a picker when several players match)
- Pulls their current-season game log via [`nba_api`](https://github.com/swar/nba_api)
- Filters out games with very few minutes played
- For points, rebounds, assists, and 3-pointers made, calculates the over/under hit rate across their last 10 games
- Accepts any line you type in, so you can compare lines from different bookmakers

## Example

```
Player full name here: Donovan Mitchell

Donovan Mitchell: 10 games, Nov 5, 2026 to Nov 25, 2026
Line for points: 24.5
  points: over 24.5 = 60%, under = 40%
```

## Roadmap

- [x] Player lookup and game log retrieval
- [x] Over/under hit rate from a user-entered line
- [ ] Team selector and active roster list
- [ ] Today's games and schedule
- [ ] Injury and availability filtering
- [ ] Minutes-consistency check
- [ ] Opponent defensive adjustments
- [ ] Prediction logging and backtesting
- [ ] Simple web interface

## Setup

Requires Python 3.10+ and [uv](https://docs.astral.sh/uv/).

```
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
uv sync
uv run main.py
```

## How to read the results

A hit rate is a summary of past games, not a prediction. A 10-game sample is small, and bookmakers set lines to make both sides roughly even, so use this as one input among others.

## Disclaimer

This project is for analysis and learning. It doesn't guarantee outcomes and isn't betting advice. Only bet what you can afford to lose, and follow the laws in your area.