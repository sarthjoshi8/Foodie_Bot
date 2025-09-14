
import re, json, random, sqlite3, os
DB = os.path.join(os.path.dirname(__file__), '..', 'db', 'foodiebot.db')

ENGAGEMENT_FACTORS = {
    'specific_preferences': 15,
    'dietary_restrictions': 10,
    'budget_mention': 5,
    'mood_indication': 20,
    'question_asking': 10,
    'enthusiasm_words': 8,
    'price_inquiry': 25,
    'order_intent': 30,
}
NEGATIVE_FACTORS = {
    'hesitation': -10,
    'budget_concern': -15,
    'dietary_conflict': -20,
    'rejection': -25,
    'delay_response': -5,
}

enthusiasm = set(['amazing','perfect','love','great','yum','yummy','delicious','awesome','sounds good','yes','yeah','sure','ok'])

def _db_query(sql, params=()):
    conn = sqlite3.connect(DB); c = conn.cursor()
    rows = c.execute(sql, params).fetchall()
    conn.close(); return rows

def compute_interest_and_reply(text):
    textl = text.lower()
    score = 30
    if re.search(r'\b(spicy|hot|chili|jalape|sriracha)\b', textl):
        score += ENGAGEMENT_FACTORS['specific_preferences']
    if re.search(r'\b(vegetarian|vegan|no meat|veg)\b', textl):
        score += ENGAGEMENT_FACTORS['dietary_restrictions']
    if re.search(r'\b(under \$?\d+|under|<\$)\b', textl):
        score += ENGAGEMENT_FACTORS['budget_mention']
    if re.search(r'\b(adventurous|feeling|mood|craving|want)\b', textl):
        score += ENGAGEMENT_FACTORS['mood_indication']
    if '?' in textl:
        score += ENGAGEMENT_FACTORS['question_asking']
    if any(w in textl for w in enthusiasm):
        score += ENGAGEMENT_FACTORS['enthusiasm_words']
    if re.search(r'\b(add to cart|i\'" + "ll take|order|buy|checkout)\b', textl):
        score += ENGAGEMENT_FACTORS['order_intent']
    if re.search(r'\b(maybe|not sure|later)\b', textl):
        score += NEGATIVE_FACTORS['hesitation']

    score = max(0, min(100, score + random.randint(-5,5)))
    reply_candidates = [
        "Nice choice — I found some tasty picks for you. Want to hear a top recommendation?",
        "Yum! I've got a few options that match. Shall I show the spiciest one?",
        "Great — I can narrow these down. Any dietary restrictions I should know?",
        "Sounds good! I see a popular option under your budget. Want details?"
    ]
    reply = random.choice(reply_candidates)
    return score, reply

def log_conversation(user_text, bot_text, interest_score):
    conn = sqlite3.connect(DB); c = conn.cursor()
    c.execute('''INSERT INTO conversations (user_text, bot_text, interest_score) VALUES (?,?,?)''', (user_text, bot_text, interest_score))
    conn.commit(); conn.close()
