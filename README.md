# Olympic Insights 2026

### AI-Powered Olympic Analytics Platform

> A full-stack web platform that collects, analyzes, and visualizes social media conversations about the Olympic Games using NLP, SQL databases, and interactive dashboards.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00)
![Chart.js](https://img.shields.io/badge/Chart.js-4.4-FF6384?logo=chartdotjs&logoColor=white)
![Leaflet](https://img.shields.io/badge/Leaflet-1.9-199900?logo=leaflet&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?logo=bootstrap&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Project Overview

Olympic Insights 2026 is not just a dashboard — it is a **complete analytics platform** that:

1. **Collects** tweets from X (Twitter) API about the Olympic Games
2. **Stores** structured data in a relational SQL database with 7 normalized tables
3. **Analyzes** sentiment using BERT-based NLP models
4. **Visualizes** insights through an interactive web application with charts, maps, and leaderboards

The platform connects real Olympic results (medal standings) with public sentiment, enabling analysis of how sporting events influence social media conversations worldwide.

---

## Architecture

```
X (Twitter) API
       │
       ▼
 Python Scraper (Tweepy)
       │
       ▼
 Data Cleaning (Pandas)
       │
       ▼
 AI Sentiment Analysis (BERT)
       │
       ▼
 SQL Database (SQLite / PostgreSQL)
       │
       ▼
 Flask REST API
       │
       ▼
 Interactive Web Dashboard
 (Bootstrap + Chart.js + Leaflet.js)
```

---

## Features

### Analytics Dashboard
- **7 KPI Cards** — Total tweets, users, countries, sports, athletes, engagement, sentiment
- **Tweets Over Time** — Line chart showing daily tweet volume
- **Tweets by Sport** — Horizontal bar chart ranking sports by popularity
- **Tweets by Language** — Doughnut chart showing language distribution
- **Sentiment Timeline** — Stacked bar chart tracking positive/neutral/negative over time
- **Top Athletes** — Bar chart of most mentioned athletes
- **Top Hashtags** — Ranked hashtag frequency chart
- **Engagement Trends** — Multi-line chart (likes, retweets, replies)

### Interactive World Map
- **Sized markers** — Circle radius proportional to tweet volume per country
- **Color-coded sentiment** — Green (positive), yellow (mixed), red (negative)
- **Click-to-explore** — Click any country to see detailed analytics panel:
  - Tweet count & user count
  - Average sentiment score
  - Top sport & athlete
  - Medal count (gold/silver/bronze)

### Medal Standings
- **Summary cards** — Total gold, silver, bronze across all countries
- **Stacked bar chart** — Top 10 countries by medal type
- **Distribution doughnut** — Medal share visualization
- **Full sortable table** — Complete medal standings with rankings

### Athletes Leaderboard
- **Mention rankings** — Horizontal bar chart of top 10 athletes
- **Distribution pie** — Share of total mentions
- **Detailed table** — With popularity progress bars

---

## Database Schema

The platform uses a fully normalized relational database with 7 tables:

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  Countries   │     │    Users     │     │   Sports    │
├─────────────┤     ├──────────────┤     ├─────────────┤
│ id (PK)     │◄────│ country_id   │     │ id (PK)     │
│ name        │     │ id (PK)      │     │ name        │
│ iso_code    │     │ username     │     └──────┬──────┘
│ latitude    │     │ followers    │            │
│ longitude   │     │ verified     │            │
└──────┬──────┘     └──────┬──────┘            │
       │                   │                   │
       │            ┌──────┴──────┐            │
       │            │   Tweets    │            │
       │            ├─────────────┤            │
       │            │ id (PK)     │            │
       │            │ user_id (FK)│────────────┘
       │            │ text        │
       │            │ sentiment   │──────┐
       │            │ sport_id(FK)│      │
       │            │ athlete_id  │      │
       │            │ likes       │      │
       │            │ retweets    │      │
       │            └─────────────┘      │
       │                                 │
┌──────┴──────┐     ┌─────────────┐     │
│   Medals    │     │  Athletes   │◄────┘
├─────────────┤     ├─────────────┤
│ country_id  │     │ id (PK)     │
│ gold        │     │ name        │
│ silver      │     │ country     │
│ bronze      │     │ sport_id(FK)│
│ rank        │     │ gender      │
└─────────────┘     └─────────────┘

                    ┌─────────────┐
                    │  Hashtags   │
                    ├─────────────┤
                    │ id (PK)     │
                    │ tag         │
                    │ frequency   │
                    └─────────────┘
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/kpis` | Dashboard KPI summary |
| GET | `/api/tweets-over-time` | Daily tweet counts |
| GET | `/api/tweets-by-country` | Tweet volume & sentiment per country |
| GET | `/api/tweets-by-sport` | Tweet count per sport |
| GET | `/api/tweets-by-language` | Tweet count per language |
| GET | `/api/sentiment-timeline` | Daily sentiment breakdown |
| GET | `/api/top-athletes` | Top 10 mentioned athletes |
| GET | `/api/top-hashtags` | Top 15 hashtags by frequency |
| GET | `/api/engagement` | Daily likes, retweets, replies |
| GET | `/api/medals-table` | Full medal standings |
| GET | `/api/country/<name>` | Detailed country analytics |

---

## Technologies Used

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Backend** | Python 3.10+ | Core language |
| **Web Framework** | Flask 3.0 | REST API & routing |
| **ORM** | SQLAlchemy 2.0 | Database abstraction |
| **Database** | SQLite (dev) / PostgreSQL (prod) | Data storage |
| **Data Collection** | Tweepy | X (Twitter) API client |
| **NLP** | BERT / Transformers | Sentiment analysis |
| **Data Processing** | Pandas, NumPy | Data cleaning & transformation |
| **Frontend** | HTML5, CSS3, JavaScript | UI structure & interactivity |
| **UI Framework** | Bootstrap 5.3 | Responsive design |
| **Charts** | Chart.js 4.4 | Interactive visualizations |
| **Maps** | Leaflet.js + CARTO | Geographic data visualization |
| **Geocoding** | Geopy | Location coordinate resolution |

---

## Project Structure

```
olympic-insights-2026/
│
├── README.md
├── requirements.txt
├── run.py                          # Application entry point
├── LICENSE
├── .gitignore
│
├── app/
│   ├── __init__.py                 # Flask app factory
│   ├── models.py                   # SQLAlchemy database models
│   ├── routes.py                   # API endpoints & page routes
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css           # Custom dark theme styles
│   │   └── js/
│   │       ├── app.js              # Global Chart.js config
│   │       ├── dashboard.js        # Dashboard chart logic
│   │       └── map.js              # Leaflet map initialization
│   │
│   └── templates/
│       ├── base.html               # Base template with navbar
│       ├── index.html              # Landing page
│       ├── dashboard.html          # Analytics dashboard
│       ├── map.html                # Interactive world map
│       ├── athletes.html           # Athletes leaderboard
│       └── medals.html             # Medal standings
│
├── scripts/
│   └── seed_database.py            # Demo data seeder
│
├── data/                           # Dataset storage
└── reports/                        # Project reports
```

---

## How to Run

```bash
# Clone the repository
git clone https://github.com/Rolw4-53872/olympic-insights-2026.git
cd olympic-insights-2026

# Create virtual environment
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Seed the database with demo data
python scripts/seed_database.py

# Run the application
python run.py
```

Open your browser and navigate to **http://localhost:5000**

---

## Pages

| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | Landing page with feature overview |
| Dashboard | `/dashboard` | Full analytics with 8+ charts |
| World Map | `/map` | Interactive geographic visualization |
| Athletes | `/athletes` | Athlete mention rankings |
| Medals | `/medals` | Olympic medal standings |

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
