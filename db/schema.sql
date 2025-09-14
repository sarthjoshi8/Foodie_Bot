PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS products (
    product_id TEXT PRIMARY KEY,
    name TEXT,
    category TEXT,
    description TEXT,
    ingredients TEXT,
    price REAL,
    calories INTEGER,
    prep_time TEXT,
    dietary_tags TEXT,
    mood_tags TEXT,
    allergens TEXT,
    popularity_score INTEGER,
    chef_special INTEGER,
    limited_time INTEGER,
    spice_level INTEGER,
    image_prompt TEXT
);

CREATE TABLE IF NOT EXISTS conversations (
    conv_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_text TEXT,
    bot_text TEXT,
    interest_score INTEGER,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);