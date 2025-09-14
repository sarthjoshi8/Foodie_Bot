import sqlite3, json, sys
conn = sqlite3.connect('foodiebot.db')
c = conn.cursor()
with open('../data/products.json','r',encoding='utf-8') as f:
    products = json.load(f)
for p in products:
    c.execute('''INSERT OR REPLACE INTO products VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''', (
        p['product_id'], p['name'], p['category'], p['description'],
        json.dumps(p['ingredients']), p['price'], p['calories'], p['prep_time'],
        json.dumps(p['dietary_tags']), json.dumps(p['mood_tags']), json.dumps(p['allergens']),
        p['popularity_score'], int(p['chef_special']), int(p['limited_time']), p['spice_level'],
        p['image_prompt']
    ))
conn.commit()
print('Inserted', len(products), 'products into foodiebot.db')
