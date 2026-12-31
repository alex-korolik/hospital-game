import sqlite3, time

DB = "game.db"

def init():
    with sqlite3.connect(DB) as c:
        c.execute("""CREATE TABLE IF NOT EXISTS players (
            user_id INTEGER PRIMARY KEY,
            beds INTEGER DEFAULT 10,
            meds INTEGER DEFAULT 50,
            money INTEGER DEFAULT 100,
            patients INTEGER DEFAULT 0,
            last_tick INTEGER DEFAULT 0
        )""")

def get_player(user_id):
    with sqlite3.connect(DB) as c:
        c.row_factory = sqlite3.Row
        row = c.execute("SELECT * FROM players WHERE user_id=?", (user_id,)).fetchone()
        if not row:
            c.execute("INSERT INTO players(user_id, last_tick) VALUES(?,?)", (user_id, int(time.time())))
            row = c.execute("SELECT * FROM players WHERE user_id=?", (user_id,)).fetchone()
        return dict(row)

def update_player(user_id, **kwargs):
    with sqlite3.connect(DB) as c:
        keys = ", ".join(f"{k}=?" for k in kwargs)
        c.execute(f"UPDATE players SET {keys} WHERE user_id=?", (*kwargs.values(), user_id))

def tick(user_id):
    p = get_player(user_id)
    now = int(time.time())
    elapsed = now - p["last_tick"]
    if elapsed < 5:
        return p
    new_patients = min(p["beds"], p["patients"] + elapsed // 10)
    meds_used = new_patients // 2
    meds = max(0, p["meds"] - meds_used)
    money = p["money"] + new_patients * 5
    update_player(user_id, patients=new_patients, meds=meds, money=money, last_tick=now)
    return get_player(user_id)
