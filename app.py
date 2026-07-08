from flask import Flask, render_template, request, redirect, url_for, jsonify
import os
import uuid

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-key-for-parody')

# In-memory database
reviews = []
# Seed data
seed_data = [
    {
        'id': 1,
        'username': 'usa_fan_1776',
        'text': "I got the Trump passport! It's beautiful. The gold accents are amazing. Appointment was easy to get, but I waited 3 hours. Worth it for the 'patriot' factor.",
        'stars': 5,
        'likes': 12
    },
    {
        'id': 2,
        'username': 'dubious_traveler',
        'text': "I specifically went to avoid the Trump passport, but they gave it to me anyway. I asked for the standard one and they said 'only this is available'. Very frustrating.",
        'stars': 1,
        'likes': 8
    },
    {
        'id': 3,
        'username': 'neutral_mike',
        'text': "It's just a passport. The Trump image is a bit much, but functionally it works. The passport office staff were helpful.",
        'stars': 3,
        'likes': 2
    }
]
reviews.extend(seed_data)

def get_next_id():
    return max([r['id'] for r in reviews] + [0]) + 1

@app.route('/')
def index():
    search_query = request.args.get('q', '').strip()
    if search_query:
        filtered = [r for r in reviews if search_query.lower() in r['text'].lower() or search_query.lower() in r['username'].lower()]
    else:
        filtered = reviews
    return render_template('index.html', reviews=filtered, search_query=search_query)

@app.route('/', methods=['POST'])
def create_review():
    username = request.form.get('username', '').strip()
    text = request.form.get('text', '').strip()
    stars = request.form.get('stars', 3, type=int)
    if not username or not text:
        return redirect(url_for('index'))
    if stars < 1: stars = 1
    if stars > 5: stars = 5
    new_review = {
        'id': get_next_id(),
        'username': username[:50],
        'text': text[:500],
        'stars': stars,
        'likes': 0
    }
    reviews.append(new_review)
    return redirect(url_for('index') + '#new-review')

@app.route('/review/<int:review_id>')
def review_detail(review_id):
    review = next((r for r in reviews if r['id'] == review_id), None)
    if review is None:
        return "Review not found", 404
    return render_template('review_detail.html', review=review)

@app.route('/review/<int:review_id>/like', methods=['POST'])
def like_review(review_id):
    review = next((r for r in reviews if r['id'] == review_id), None)
    if review is None:
        return "Review not found", 404
    review['likes'] += 1
    return redirect(request.referrer or url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
# good enough
# works
