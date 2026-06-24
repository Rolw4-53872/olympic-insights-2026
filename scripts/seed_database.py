"""Seed the database with realistic demo data for Olympic Insights 2026."""
import sys, os, random
from datetime import datetime, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app import create_app
from app.models import db, Country, Sport, Athlete, User, Tweet, Hashtag, Medal

random.seed(42)

COUNTRIES = [
    ('United States', 'US', 38.0, -97.0),
    ('China', 'CN', 35.0, 105.0),
    ('Japan', 'JP', 36.0, 138.0),
    ('Great Britain', 'GB', 54.0, -2.0),
    ('France', 'FR', 46.0, 2.0),
    ('Germany', 'DE', 51.0, 10.0),
    ('Australia', 'AU', -25.0, 135.0),
    ('Italy', 'IT', 42.0, 12.0),
    ('Canada', 'CA', 56.0, -106.0),
    ('Brazil', 'BR', -14.0, -51.0),
    ('South Korea', 'KR', 36.0, 128.0),
    ('Netherlands', 'NL', 52.0, 5.0),
    ('Russia', 'RU', 60.0, 100.0),
    ('Kenya', 'KE', 0.0, 38.0),
    ('Jamaica', 'JM', 18.1, -77.3),
    ('Spain', 'ES', 40.0, -4.0),
    ('India', 'IN', 21.0, 78.0),
    ('Saudi Arabia', 'SA', 24.0, 45.0),
    ('Mexico', 'MX', 23.0, -102.0),
    ('Sweden', 'SE', 62.0, 15.0),
    ('Norway', 'NO', 62.0, 10.0),
    ('New Zealand', 'NZ', -41.0, 174.0),
    ('Argentina', 'AR', -34.0, -64.0),
    ('Egypt', 'EG', 27.0, 30.0),
    ('Nigeria', 'NG', 10.0, 8.0),
    ('Turkey', 'TR', 39.0, 35.0),
    ('Poland', 'PL', 52.0, 20.0),
    ('Switzerland', 'CH', 47.0, 8.0),
    ('Hungary', 'HU', 47.0, 20.0),
    ('Cuba', 'CU', 22.0, -80.0),
]

SPORTS = [
    'Swimming', 'Athletics', 'Gymnastics', 'Football', 'Basketball',
    'Tennis', 'Volleyball', 'Boxing', 'Cycling', 'Diving',
    'Fencing', 'Judo', 'Wrestling', 'Rowing', 'Shooting',
    'Archery', 'Badminton', 'Table Tennis', 'Weightlifting', 'Taekwondo'
]

ATHLETES = [
    ('Katie Ledecky', 'United States', 'Swimming', 'Female'),
    ('Caeleb Dressel', 'United States', 'Swimming', 'Male'),
    ('Usain Bolt Jr', 'Jamaica', 'Athletics', 'Male'),
    ('Simone Biles', 'United States', 'Gymnastics', 'Female'),
    ('Teddy Riner', 'France', 'Judo', 'Male'),
    ('Eliud Kipchoge', 'Kenya', 'Athletics', 'Male'),
    ('Naomi Osaka', 'Japan', 'Tennis', 'Female'),
    ('Neeraj Chopra', 'India', 'Athletics', 'Male'),
    ('Zhang Yufei', 'China', 'Swimming', 'Female'),
    ('Mondo Duplantis', 'Sweden', 'Athletics', 'Male'),
    ('Leon Marchand', 'France', 'Swimming', 'Male'),
    ('Carlos Alcaraz', 'Spain', 'Tennis', 'Male'),
    ('Emma McKeon', 'Australia', 'Swimming', 'Female'),
    ('Shelly-Ann Fraser', 'Jamaica', 'Athletics', 'Female'),
    ('Ma Long', 'China', 'Table Tennis', 'Male'),
    ('Kohei Uchimura', 'Japan', 'Gymnastics', 'Male'),
    ('Adam Peaty', 'Great Britain', 'Swimming', 'Male'),
    ('Malaika Mihambo', 'Germany', 'Athletics', 'Female'),
    ('Nelly Korda', 'United States', 'Cycling', 'Female'),
    ('Djokovic Novak', 'Italy', 'Tennis', 'Male'),
]

HASHTAGS = [
    'Olympics2026', 'OlympicGames', 'Gold', 'Silver', 'Bronze',
    'TeamUSA', 'Swimming', 'Athletics', 'Gymnastics', 'WorldRecord',
    'Champion', 'Victory', 'MedalCount', 'OpeningCeremony', 'ClosingCeremony',
    'OlympicSpirit', 'GoForGold', 'ProudMoment', 'OlympicDream', 'SportIsLife',
    'Inspiration', 'NeverGiveUp', 'LegendaryPerformance', 'HistoryMade', 'Unstoppable'
]

LANGUAGES = ['en', 'en', 'en', 'en', 'es', 'fr', 'ja', 'zh', 'ar', 'de', 'pt', 'ko', 'it', 'tr', 'hi']

POSITIVE_TEXTS = [
    "What an incredible performance! Absolutely stunning! #Olympics2026",
    "Gold medal well deserved! This athlete is a true champion!",
    "History in the making! What a moment for the sport!",
    "Unbelievable! New world record at the Olympics! So proud!",
    "This is why we love the Olympics. Pure excellence and determination!",
    "Watching this performance gave me chills. Legendary athlete!",
    "So inspired by this athlete's journey to Olympic gold!",
    "The whole stadium erupted! What a finish! #GoForGold",
    "Dreams do come true! Olympic champion at last! Amazing!",
    "This is the greatest Olympic moment I've ever witnessed!",
    "Proud of our team! They gave everything on the field!",
    "The training, the sacrifice, the glory. This is what Olympics mean!",
]

NEGATIVE_TEXTS = [
    "Controversial decision by the judges. This doesn't seem fair.",
    "Disappointed with the officiating today. Athletes deserved better.",
    "Such a heartbreaking loss. The team had so much potential.",
    "Doping scandal overshadows the competition. Clean sport matters!",
    "Poor organization at the venue. Fans deserve better experience.",
    "Injury during the event. Hoping for a speedy recovery.",
]

NEUTRAL_TEXTS = [
    "The competition continues tomorrow with the next round of heats.",
    "Updated schedule for tomorrow's events has been released.",
    "Athletes are preparing for the upcoming semifinal round.",
    "Results from today's qualifiers are now available.",
    "Weather conditions may affect outdoor events tomorrow.",
]

MEDALS_DATA = [
    ('United States', 39, 41, 33, 1),
    ('China', 38, 32, 19, 2),
    ('Japan', 27, 14, 17, 3),
    ('Great Britain', 22, 21, 22, 4),
    ('France', 16, 20, 23, 5),
    ('Germany', 12, 11, 18, 6),
    ('Australia', 17, 7, 22, 7),
    ('Italy', 10, 10, 20, 8),
    ('Canada', 7, 6, 11, 9),
    ('Brazil', 7, 6, 8, 10),
    ('South Korea', 6, 4, 10, 11),
    ('Netherlands', 10, 12, 14, 12),
    ('Kenya', 4, 4, 2, 13),
    ('Jamaica', 4, 1, 4, 14),
    ('Cuba', 7, 3, 5, 15),
    ('Hungary', 6, 7, 7, 16),
    ('Spain', 3, 8, 6, 17),
    ('Sweden', 3, 6, 2, 18),
    ('India', 1, 2, 4, 19),
    ('Saudi Arabia', 1, 0, 1, 20),
    ('New Zealand', 7, 6, 7, 21),
    ('Norway', 4, 2, 2, 22),
    ('Switzerland', 3, 4, 6, 23),
    ('Turkey', 2, 2, 9, 24),
    ('Poland', 4, 5, 5, 25),
    ('Egypt', 1, 1, 4, 26),
    ('Nigeria', 1, 1, 3, 27),
    ('Mexico', 0, 2, 3, 28),
    ('Argentina', 1, 1, 2, 29),
    ('Russia', 6, 12, 14, 30),
]


def seed():
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()
        print("Database reset.")

        # Countries
        country_map = {}
        for name, iso, lat, lng in COUNTRIES:
            c = Country(name=name, iso_code=iso, latitude=lat, longitude=lng)
            db.session.add(c)
            country_map[name] = c
        db.session.flush()
        print(f"Added {len(COUNTRIES)} countries.")

        # Sports
        sport_map = {}
        for name in SPORTS:
            s = Sport(name=name)
            db.session.add(s)
            sport_map[name] = s
        db.session.flush()
        print(f"Added {len(SPORTS)} sports.")

        # Athletes
        athlete_map = {}
        for name, country, sport, gender in ATHLETES:
            a = Athlete(name=name, country=country, sport_id=sport_map[sport].id, gender=gender)
            db.session.add(a)
            athlete_map[name] = a
        db.session.flush()
        print(f"Added {len(ATHLETES)} athletes.")

        # Hashtags
        hashtag_map = {}
        for tag in HASHTAGS:
            h = Hashtag(tag=tag, frequency=random.randint(500, 15000))
            db.session.add(h)
            hashtag_map[tag] = h
        db.session.flush()
        print(f"Added {len(HASHTAGS)} hashtags.")

        # Medals
        for name, g, s, b, r in MEDALS_DATA:
            if name in country_map:
                m = Medal(country_id=country_map[name].id, gold=g, silver=s, bronze=b, rank=r)
                db.session.add(m)
        db.session.flush()
        print(f"Added {len(MEDALS_DATA)} medal records.")

        # Users (500)
        users = []
        country_list = list(country_map.values())
        country_weights = [10, 8, 7, 6, 5, 4, 4, 3, 3, 3, 2, 2, 2, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
        for i in range(500):
            c = random.choices(country_list, weights=country_weights[:len(country_list)])[0]
            u = User(
                username=f"user_{i:04d}",
                followers=random.randint(10, 500000),
                country_id=c.id,
                verified=random.random() < 0.05,
                created_at=datetime(2020, 1, 1) + timedelta(days=random.randint(0, 2000))
            )
            db.session.add(u)
            users.append(u)
        db.session.flush()
        print("Added 500 users.")

        # Tweets (5000)
        base_date = datetime(2026, 7, 20)
        athlete_list = list(athlete_map.values())
        sport_list = list(sport_map.values())

        for i in range(5000):
            sentiment_roll = random.random()
            if sentiment_roll < 0.62:
                sentiment = 'positive'
                text = random.choice(POSITIVE_TEXTS)
                score = round(random.uniform(0.6, 0.98), 2)
            elif sentiment_roll < 0.82:
                sentiment = 'neutral'
                text = random.choice(NEUTRAL_TEXTS)
                score = round(random.uniform(0.35, 0.65), 2)
            else:
                sentiment = 'negative'
                text = random.choice(NEGATIVE_TEXTS)
                score = round(random.uniform(0.05, 0.38), 2)

            user = random.choice(users)
            sport = random.choice(sport_list)
            athlete = random.choice(athlete_list) if random.random() < 0.6 else None

            t = Tweet(
                tweet_id=f"tw_{i:06d}",
                user_id=user.id,
                text=text,
                language=random.choice(LANGUAGES),
                created_at=base_date + timedelta(
                    days=random.randint(0, 16),
                    hours=random.randint(0, 23),
                    minutes=random.randint(0, 59)
                ),
                likes=random.randint(0, 50000),
                replies=random.randint(0, 2000),
                retweets=random.randint(0, 20000),
                views=random.randint(100, 5000000),
                sentiment=sentiment,
                sentiment_score=score,
                latitude=user.country.latitude + random.uniform(-2, 2) if user.country else None,
                longitude=user.country.longitude + random.uniform(-2, 2) if user.country else None,
                location_type='exact' if random.random() < 0.3 else 'estimated',
                sport_id=sport.id,
                athlete_id=athlete.id if athlete else None
            )
            db.session.add(t)

        db.session.commit()
        print("Added 5000 tweets.")
        print("\nDatabase seeded successfully!")
        print(f"  Countries: {Country.query.count()}")
        print(f"  Sports: {Sport.query.count()}")
        print(f"  Athletes: {Athlete.query.count()}")
        print(f"  Users: {User.query.count()}")
        print(f"  Tweets: {Tweet.query.count()}")
        print(f"  Hashtags: {Hashtag.query.count()}")
        print(f"  Medals: {Medal.query.count()}")


if __name__ == '__main__':
    seed()
