import sqlite3
from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI(title="Yeridigm Shop")
DB = "shop.db"

PRODUCTS = [
    ("stars", "⭐ Звёзды", "Telegram Stars"),
    ("robux", "🟦 Robux", "Roblox"),
    ("gifts", "🎁 Удалённые подарки", "Подарки"),
    ("boost", "📈 Накрутка", "Продвижение"),
    ("numbers", "📱 Вирт. номера", "Виртуальные номера"),
    ("physical", "📦 Физ. товары", "Физические товары"),
]

def init_db():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        code TEXT UNIQUE NOT NULL,
        title TEXT NOT NULL,
        description TEXT NOT NULL
    )""")
    for code, title, desc in PRODUCTS:
        cur.execute(
            "INSERT OR IGNORE INTO products(code,title,description) VALUES(?,?,?)",
            (code, title, desc)
        )
    con.commit()
    con.close()

init_db()

@app.get("/")
def index():
    return FileResponse("web/index.html")

@app.get("/api/products")
def products():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    rows = con.execute("SELECT * FROM products ORDER BY id").fetchall()
    con.close()
    return [dict(r) for r in rows]
