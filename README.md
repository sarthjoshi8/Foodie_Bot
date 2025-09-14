# 🍔 FoodieBot — Database-Driven Conversational Fast Food System

FoodieBot is a **database-driven conversational AI bot** that helps customers discover fast-food items through natural dialogue.  
It uses **interest scoring**, a **recommendation engine**, and a **lightweight analytics tracker** to simulate a real fast-food ordering assistant.

---

## 🚀 Features
- **100 handcrafted fast-food products** across 10 categories (`/data/products.json`).
- **SQLite database** with schema, loader, and query integration.
- **Conversational AI engine** with interest scoring (0–100%) based on:
  - Preferences (spicy, vegan, etc.)
  - Mood & cravings
  - Budget mentions
  - Enthusiasm / order intent
- **Smart recommendations**:
  - Preference & mood matching
  - Budget filtering
  - Dietary/allergen filtering
- **Analytics dashboard (basic)**:
  - Logs conversations
  - Tracks interest scores

---

## 🏗️ Project Structure
```
FoodieBot/
│── data/               # Product dataset (100 items)
│── db/                 # Schema + loader for SQLite
│── src/                # Flask backend, chatbot, recommender, analytics
│── ui/                 # Simple chat frontend (HTML/CSS/JS)
│── docs/               # Documentation
│── requirements.txt    # Python dependencies
│── run.sh              # Quick start script
```

---

## ⚡ Quick Start

### 1. Clone repo & install dependencies
```bash
git clone https://github.com/<your-username>/FoodieBot.git
cd FoodieBot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Initialize database
```bash
python3 -c "import src.database as d; d.init_db()"
```

### 3. Run the app
```bash
python3 src/app.py
```

### 4. Open in browser
Visit 👉 [http://localhost:5000](http://localhost:5000)  
Try messages like:
- `I want something spicy and adventurous under $10`
- `I'm vegan, any recommendations?`
- `What's the spiciest burger you have?`

---

## 🖥️ Demo Preview
- 💬 Real-time chat interface  
- 📊 Interest score displayed live (0–100%)  
- 🍕 Product recommendations pulled from database  

---

## 📚 Tech Stack
- **Backend:** Python, Flask  
- **Database:** SQLite (schema + loader included)  
- **Frontend:** HTML, CSS, JS (simple chat UI)  
- **Analytics:** Conversation logging + scoring  

---

## 📊 Future Improvements
- Add collaborative filtering recommendations
- Integrate **Streamlit dashboard** for analytics
- Support **PostgreSQL/MongoDB** in addition to SQLite
- Deploy to **Heroku/Railway/Render**

---

## 📄 License
This project is for **academic/demo purposes**. Licensed under **CC-BY-NC 4.0** (non-commercial use).

---

👨‍💻 Developed by *Sarth Hemant Joshi*  
*VIT Vellore — 2025*
