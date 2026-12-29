# DebLiga

**The website that ran a real debate tournament.** DebLiga handled the 2026 Debate League of the Literary and Debating Club at NIT Jalandhar, from the player auction to the final.

[**Visit the live site**](https://debliga.ladcnitj.workers.dev/)

![The DebLiga home page](docs/home.png)

| 8 teams | 40 speakers | 12 group-stage debates | 6th edition |
|:---:|:---:|:---:|:---:|

## Why it exists

A debate league creates a lot of small facts: who bought which speaker, who spoke third, who won on reply speeches, who still has a chance of reaching the semi-finals. DebLiga puts them all on one site that the whole college could check.

## What it does

- **Auction:** each team leader gets 50,000 points to buy speakers. The site tracks every price and what's left.
- **Schedule and results:** rounds, motions, sides, speaker scores and reply speeches.
- **Standings:** worked out from the results, by wins and then average team score.
- **Speaker rankings:** each speaker's average across the tournament.
- **Knockouts:** semi-finals, third place and the final, filled in from the group results.
- **Hall of fame:** champions of every edition since 2021.

![Pool standings, calculated from debate results](docs/standings.png)

## How it's built

**FastAPI**, **SQLAlchemy** and **SQLite**, with pages in **Jinja2**, plain CSS and plain JavaScript.

| File | What's in it |
|---|---|
| `main.py` | Pages, the API, and the standings and ranking rules |
| `models.py`, `schemas.py` | Database tables and input checks |
| `season_2026.py` | The official 2026 draw and results |
| `admin_auth.py` | Admin sign-in |
| `test_db.py`, `test_admin_auth.py` | 29 tests |

Anyone can read the tournament data. Changing it needs an admin session, and a test checks every route that writes to make sure of that.

## Run it yourself

```bash
git clone https://github.com/AshmitThakur/DebLiga-.git
cd DebLiga-
python -m venv .venv
.venv\Scripts\activate          # macOS or Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000`. The 2026 season loads by itself.

To use `/admin`, set `ADMIN_PASSKEY` before starting the server. Admin stays locked without it. `.env.example` lists every setting.

Run the tests with `python -m unittest`.

---

Built by [Ashmit Thakur](https://github.com/AshmitThakur) for the Literary and Debating Club, NIT Jalandhar.
