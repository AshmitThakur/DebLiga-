# DebLiga 🎙️

**A full-stack debate tournament management platform built for the Literary and Debating Club, NIT Jalandhar.**

🌐 **Live Website:** https://debliga.ladcnitj.workers.dev/

DebLiga was built to manage the complete lifecycle of the **LADC Debate League 2026 — 6th Edition**, from auctions and league-stage fixtures to speaker rankings, standings, knockout progression, and final results.

The platform was deployed and used during the tournament, taking DebLiga from an idea into a real tournament-management system.

---

## 🏆 LADC Debate League 2026

DebLiga served as the digital platform for the **6th Edition of the LADC Debate League**.

The platform manages and displays:

- Tournament teams and pools
- Debate rounds and motions
- Government and Opposition matchups
- Round results
- Individual speaker scores
- Team standings
- Speaker rankings
- Semifinal and final progression
- Tournament auction data
- Historical winners and tournament records

👉 **Explore the live tournament:**  
https://debliga.ladcnitj.workers.dev/

---

## ✨ Features

### 📊 Tournament Standings

DebLiga automatically calculates and displays team standings based on tournament results and accumulated performance.

Teams can track their progress throughout the league stage before qualification to the knockout rounds.

---

### 🎤 Speaker Rankings

Individual speaker performances are recorded for each debate.

The platform calculates:

- Total speaker score
- Number of debates
- Average speaker score
- Overall speaker ranking

This allows participants to follow the individual speaker tab throughout the tournament.

---

### ⚔️ Tournament Progression

The Debate League follows a:

**League / Pool Stage → Semifinals → Final**

structure.

Results from the league stage determine the qualifying teams, after which DebLiga handles the progression into the knockout rounds.

The system also records semifinal results, finalists, and tournament placements.

---

### 📝 Debate Management

Each debate can contain:

- Round number
- Motion
- Competing teams
- Government and Opposition sides
- Winner
- Speaker performances
- Speaker scores
- Reply speech scores

This keeps the complete record of every debate within the tournament.

---

### 🔨 Debate League Auction

DebLiga also includes the Debate League auction system.

For each team, the platform can track:

- Team leader
- Purchased speakers
- Individual purchase values
- Total amount spent
- Remaining purse
- Highest purchases

This allows the auction stage of the Debate League to remain connected with the tournament itself.

---

### 🏛️ Tournament History & Hall of Fame

DebLiga preserves the history of previous editions of the Debate League.

The platform includes a **Hall of Fame** containing previous champions and tournament records, helping maintain a permanent archive instead of losing tournament information after every edition.

---

## 🛠️ Tech Stack

### Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic

### Frontend

- Jinja2 Templates
- HTML
- CSS
- JavaScript

### Server / Deployment

- Uvicorn
- Cloudflare

---

## 📁 Project Structure

```text
DebLiga-
│
├── main.py
├── models.py
├── schemas.py
├── database.py
├── season_2026.py
├── requirements.txt
│
├── templates/
│
└── static/
```

---

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/AshmitThakur/DebLiga-.git
cd DebLiga-
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS / Linux

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
uvicorn main:app --reload
```

### 6. Open the application

```text
http://127.0.0.1:8000
```

---

## 💡 Why DebLiga?

Running a debate tournament involves much more than simply scheduling rounds.

Organizers need to manage teams, fixtures, motions, results, speaker scores, standings, and qualification scenarios.

Participants need a reliable place to see their matchups and follow their performance.

Once a tournament ends, much of this information is often scattered across spreadsheets, forms, and messages.

**DebLiga brings the entire tournament into one platform.**

Most importantly, DebLiga was not built only as a demo project.

It was **built for and used during the LADC Debate League 2026 at NIT Jalandhar.**

---

## 🔮 Future Scope

DebLiga can eventually evolve into a broader debating ecosystem with features such as:

- Multi-tournament support
- Persistent debater profiles
- Personal tournament histories
- Adjudicator feedback
- Detailed motion archives
- Performance analytics
- Tournament registration
- Support for additional debate formats
- Club-level tournament management
- Historical performance tracking

---

## 👥 Contributors

Built for the **Literary and Debating Club, NIT Jalandhar**.

### Ashmit Thakur

Project development and tournament implementation.

---

## 🔗 Links

**Live Website:**  
https://debliga.ladcnitj.workers.dev/

**GitHub Repository:**  
https://github.com/AshmitThakur/DebLiga-

---

## 📜 License

This project was developed for educational and tournament-management purposes.
