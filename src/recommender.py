
import sqlite3, json, os
DB = os.path.join(os.path.dirname(__file__), '..', 'db', 'foodiebot.db')

def _conn():
    return sqlite3.connect(DB)

def _row_to_product(row):
    if not row: return None
    keys = ['product_id','name','category','description','ingredients','price','calories','prep_time','dietary_tags','mood_tags','allergens','popularity_score','chef_special','limited_time','spice_level','image_prompt']
    d = dict(zip(keys, row))
    for k in ['ingredients','dietary_tags','mood_tags','allergens']:
        try:
            d[k] = json.loads(d[k]) if isinstance(d[k], str) else d[k]
        except:
            d[k] = d[k]
    return d

def search_products(filters):
    conn = _conn()
    c = conn.cursor()
    sql = "SELECT * FROM products WHERE 1=1"
    params = []
    if 'category' in filters:
        sql += " AND category = ?"; params.append(filters['category'])
    if 'max_price' in filters:
        sql += " AND price <= ?"; params.append(filters['max_price'])
    if 'mood' in filters:
        sql += " AND mood_tags LIKE ?"; params.append('%' + filters['mood'] + '%')
    if 'diet' in filters:
        sql += " AND dietary_tags LIKE ?"; params.append('%' + filters['diet'] + '%')
    sql += " ORDER BY popularity_score DESC LIMIT 20"
    rows = c.execute(sql, params).fetchall()
    conn.close()
    return [ _row_to_product(r) for r in rows ]

def get_product_by_id(pid):
    conn = _conn(); c = conn.cursor()
    r = c.execute("SELECT * FROM products WHERE product_id = ?", (pid,)).fetchone()
    conn.close()
    return _row_to_product(r)
