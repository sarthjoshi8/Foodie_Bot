
import sqlite3, os, json
DB = os.path.join(os.path.dirname(__file__), '..', 'db', 'foodiebot.db')

def recent_conversations(limit=20):
    conn = sqlite3.connect(DB); c = conn.cursor()
    rows = c.execute("SELECT conv_id, user_text, bot_text, interest_score, timestamp FROM conversations ORDER BY conv_id DESC LIMIT ?", (limit,)).fetchall()
    conn.close()
    keys = ['conv_id','user_text','bot_text','interest_score','timestamp']
    return [dict(zip(keys, r)) for r in rows]
