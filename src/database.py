
import sqlite3, os, json, subprocess
DB = os.path.join(os.path.dirname(__file__), '..', 'db', 'foodiebot.db')
def init_db():
    p = os.path.abspath(DB)
    if os.path.exists(p):
        print('DB exists:', p)
        return
    conn = sqlite3.connect(p); c = conn.cursor()
    schema_path = os.path.join(os.path.dirname(__file__), '..', 'db', 'schema.sql')
    with open(schema_path,'r',encoding='utf-8') as f:
        schema = f.read()
    c.executescript(schema)
    conn.commit(); conn.close()
    # load products
    subprocess.run(['python3', os.path.join(os.path.dirname(__file__), '..', 'db', 'load_products.py')], check=False)
