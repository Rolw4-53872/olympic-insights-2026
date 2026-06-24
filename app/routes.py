from flask import Blueprint, render_template, jsonify, request
from .models import db, Tweet, User, Country, Sport, Athlete, Hashtag, Medal
from sqlalchemy import func, desc
from datetime import datetime, timedelta

main_bp = Blueprint('main', __name__)
api_bp = Blueprint('api', __name__)


@main_bp.route('/')
def index():
    return render_template('index.html')


@main_bp.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


@main_bp.route('/map')
def map_view():
    return render_template('map.html')


@main_bp.route('/athletes')
def athletes_view():
    return render_template('athletes.html')


@main_bp.route('/medals')
def medals_view():
    return render_template('medals.html')


# ── API Endpoints ──

@api_bp.route('/kpis')
def get_kpis():
    total_tweets = Tweet.query.count()
    total_users = User.query.count()
    total_countries = Country.query.count()
    total_sports = Sport.query.count()
    total_athletes = Athlete.query.count()

    positive = Tweet.query.filter(Tweet.sentiment == 'positive').count()
    negative = Tweet.query.filter(Tweet.sentiment == 'negative').count()
    neutral = Tweet.query.filter(Tweet.sentiment == 'neutral').count()

    pos_pct = round((positive / total_tweets * 100), 1) if total_tweets else 0
    neg_pct = round((negative / total_tweets * 100), 1) if total_tweets else 0
    total_engagement = db.session.query(
        func.sum(Tweet.likes + Tweet.retweets + Tweet.replies)
    ).scalar() or 0

    return jsonify({
        'total_tweets': total_tweets,
        'total_users': total_users,
        'total_countries': total_countries,
        'total_sports': total_sports,
        'total_athletes': total_athletes,
        'positive_pct': pos_pct,
        'negative_pct': neg_pct,
        'neutral_pct': round(100 - pos_pct - neg_pct, 1),
        'total_engagement': total_engagement
    })


@api_bp.route('/tweets-over-time')
def tweets_over_time():
    results = db.session.query(
        func.date(Tweet.created_at).label('date'),
        func.count(Tweet.id).label('count')
    ).group_by(func.date(Tweet.created_at)).order_by('date').all()

    return jsonify([{'date': str(r.date), 'count': r.count} for r in results])


@api_bp.route('/tweets-by-country')
def tweets_by_country():
    results = db.session.query(
        Country.name,
        Country.iso_code,
        Country.latitude,
        Country.longitude,
        func.count(Tweet.id).label('tweet_count'),
        func.avg(Tweet.sentiment_score).label('avg_sentiment'),
        func.sum(Tweet.likes).label('total_likes'),
        func.sum(Tweet.retweets).label('total_retweets')
    ).join(User, User.country_id == Country.id
    ).join(Tweet, Tweet.user_id == User.id
    ).group_by(Country.id).all()

    return jsonify([{
        'country': r.name,
        'iso': r.iso_code,
        'lat': r.latitude,
        'lng': r.longitude,
        'tweets': r.tweet_count,
        'sentiment': round(float(r.avg_sentiment or 0), 2),
        'likes': int(r.total_likes or 0),
        'retweets': int(r.total_retweets or 0)
    } for r in results])


@api_bp.route('/tweets-by-sport')
def tweets_by_sport():
    results = db.session.query(
        Sport.name,
        func.count(Tweet.id).label('count')
    ).join(Tweet, Tweet.sport_id == Sport.id
    ).group_by(Sport.name
    ).order_by(desc('count')).limit(15).all()

    return jsonify([{'sport': r.name, 'count': r.count} for r in results])


@api_bp.route('/tweets-by-language')
def tweets_by_language():
    results = db.session.query(
        Tweet.language,
        func.count(Tweet.id).label('count')
    ).group_by(Tweet.language
    ).order_by(desc('count')).limit(10).all()

    return jsonify([{'language': r.language or 'Unknown', 'count': r.count} for r in results])


@api_bp.route('/sentiment-timeline')
def sentiment_timeline():
    results = db.session.query(
        func.date(Tweet.created_at).label('date'),
        Tweet.sentiment,
        func.count(Tweet.id).label('count')
    ).group_by(func.date(Tweet.created_at), Tweet.sentiment
    ).order_by('date').all()

    data = {}
    for r in results:
        d = str(r.date)
        if d not in data:
            data[d] = {'date': d, 'positive': 0, 'negative': 0, 'neutral': 0}
        data[d][r.sentiment] = r.count

    return jsonify(list(data.values()))


@api_bp.route('/top-athletes')
def top_athletes():
    results = db.session.query(
        Athlete.name,
        Athlete.country,
        func.count(Tweet.id).label('mentions')
    ).join(Tweet, Tweet.athlete_id == Athlete.id
    ).group_by(Athlete.id
    ).order_by(desc('mentions')).limit(10).all()

    return jsonify([{
        'name': r.name,
        'country': r.country,
        'mentions': r.mentions
    } for r in results])


@api_bp.route('/top-hashtags')
def top_hashtags():
    results = Hashtag.query.order_by(desc(Hashtag.frequency)).limit(15).all()
    return jsonify([{'tag': h.tag, 'frequency': h.frequency} for h in results])


@api_bp.route('/engagement')
def engagement():
    results = db.session.query(
        func.date(Tweet.created_at).label('date'),
        func.sum(Tweet.likes).label('likes'),
        func.sum(Tweet.retweets).label('retweets'),
        func.sum(Tweet.replies).label('replies')
    ).group_by(func.date(Tweet.created_at)).order_by('date').all()

    return jsonify([{
        'date': str(r.date),
        'likes': int(r.likes or 0),
        'retweets': int(r.retweets or 0),
        'replies': int(r.replies or 0)
    } for r in results])


@api_bp.route('/medals-table')
def medals_table():
    results = db.session.query(
        Country.name,
        Country.iso_code,
        Medal.gold,
        Medal.silver,
        Medal.bronze,
        Medal.rank,
        (Medal.gold + Medal.silver + Medal.bronze).label('total')
    ).join(Medal, Medal.country_id == Country.id
    ).order_by(Medal.rank).all()

    return jsonify([{
        'country': r.name,
        'iso': r.iso_code,
        'gold': r.gold,
        'silver': r.silver,
        'bronze': r.bronze,
        'total': r.total,
        'rank': r.rank
    } for r in results])


@api_bp.route('/country/<country_name>')
def country_detail(country_name):
    country = Country.query.filter_by(name=country_name).first_or_404()

    tweet_count = db.session.query(func.count(Tweet.id)).join(
        User, User.id == Tweet.user_id
    ).filter(User.country_id == country.id).scalar()

    user_count = User.query.filter_by(country_id=country.id).count()

    avg_sentiment = db.session.query(func.avg(Tweet.sentiment_score)).join(
        User, User.id == Tweet.user_id
    ).filter(User.country_id == country.id).scalar()

    top_sport = db.session.query(
        Sport.name, func.count(Tweet.id).label('c')
    ).join(Tweet, Tweet.sport_id == Sport.id
    ).join(User, User.id == Tweet.user_id
    ).filter(User.country_id == country.id
    ).group_by(Sport.name).order_by(desc('c')).first()

    top_athlete = db.session.query(
        Athlete.name, func.count(Tweet.id).label('c')
    ).join(Tweet, Tweet.athlete_id == Athlete.id
    ).join(User, User.id == Tweet.user_id
    ).filter(User.country_id == country.id
    ).group_by(Athlete.name).order_by(desc('c')).first()

    medal = Medal.query.filter_by(country_id=country.id).first()

    return jsonify({
        'country': country.name,
        'iso': country.iso_code,
        'tweets': tweet_count,
        'users': user_count,
        'avg_sentiment': round(float(avg_sentiment or 0), 2),
        'top_sport': top_sport.name if top_sport else 'N/A',
        'top_athlete': top_athlete.name if top_athlete else 'N/A',
        'medals': {
            'gold': medal.gold if medal else 0,
            'silver': medal.silver if medal else 0,
            'bronze': medal.bronze if medal else 0
        } if medal else None
    })
