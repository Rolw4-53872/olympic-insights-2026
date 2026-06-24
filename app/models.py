from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Country(db.Model):
    __tablename__ = 'countries'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    iso_code = db.Column(db.String(3))
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)

    medals = db.relationship('Medal', backref='country', lazy=True)
    users = db.relationship('User', backref='country', lazy=True)


class Sport(db.Model):
    __tablename__ = 'sports'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)

    athletes = db.relationship('Athlete', backref='sport', lazy=True)
    tweets = db.relationship('Tweet', backref='sport', lazy=True)


class Athlete(db.Model):
    __tablename__ = 'athletes'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    country = db.Column(db.String(100))
    sport_id = db.Column(db.Integer, db.ForeignKey('sports.id'))
    gender = db.Column(db.String(10))

    tweets = db.relationship('Tweet', backref='athlete', lazy=True)


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    followers = db.Column(db.Integer, default=0)
    country_id = db.Column(db.Integer, db.ForeignKey('countries.id'))
    verified = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    tweets = db.relationship('Tweet', backref='user', lazy=True)


class Tweet(db.Model):
    __tablename__ = 'tweets'

    id = db.Column(db.Integer, primary_key=True)
    tweet_id = db.Column(db.String(50), unique=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    text = db.Column(db.Text, nullable=False)
    language = db.Column(db.String(10))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    likes = db.Column(db.Integer, default=0)
    replies = db.Column(db.Integer, default=0)
    retweets = db.Column(db.Integer, default=0)
    views = db.Column(db.Integer, default=0)
    sentiment = db.Column(db.String(20))
    sentiment_score = db.Column(db.Float)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    location_type = db.Column(db.String(20))
    sport_id = db.Column(db.Integer, db.ForeignKey('sports.id'))
    athlete_id = db.Column(db.Integer, db.ForeignKey('athletes.id'))


class Hashtag(db.Model):
    __tablename__ = 'hashtags'

    id = db.Column(db.Integer, primary_key=True)
    tag = db.Column(db.String(200), nullable=False, unique=True)
    frequency = db.Column(db.Integer, default=1)


class Medal(db.Model):
    __tablename__ = 'medals'

    id = db.Column(db.Integer, primary_key=True)
    country_id = db.Column(db.Integer, db.ForeignKey('countries.id'))
    gold = db.Column(db.Integer, default=0)
    silver = db.Column(db.Integer, default=0)
    bronze = db.Column(db.Integer, default=0)
    rank = db.Column(db.Integer)


tweet_hashtags = db.Table('tweet_hashtags',
    db.Column('tweet_id', db.Integer, db.ForeignKey('tweets.id'), primary_key=True),
    db.Column('hashtag_id', db.Integer, db.ForeignKey('hashtags.id'), primary_key=True)
)
