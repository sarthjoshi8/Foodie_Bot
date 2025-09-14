
from flask import Flask, request, jsonify, g, send_from_directory
import sqlite3, json, os
from recommender import search_products, get_product_by_id
from chatbot import compute_interest_and_reply, log_conversation

DATABASE = os.path.join(os.path.dirname(__file__), '..', 'db', 'foodiebot.db')

app = Flask(__name__, static_folder='../ui', static_url_path='/ui')

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route('/api/search', methods=['POST'])
def api_search():
    payload = request.json or {}
    results = search_products(payload)
    return jsonify(results)

@app.route('/api/chat', methods=['POST'])
def api_chat():
    user_text = request.json.get('message','')
    interest, reply = compute_interest_and_reply(user_text)
    log_conversation(user_text, reply, interest)
    return jsonify({'interest_score': interest, 'reply': reply})

@app.route('/api/product/<pid>')
def api_product(pid):
    p = get_product_by_id(pid)
    return jsonify(p or {})

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
