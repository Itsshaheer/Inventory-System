import sqlite3, json
from datetime import date, timedelta

conn = sqlite3.connect("pantry.db")
cur = conn.cursor()

# Initialize DB on first run
with open("schema.sql") as f:
    cur.executescript(f.read())

today = date.today()
soon = (today + timedelta(days=3)).isoformat()

# SQL query finds low-stock or expiring-soon items
rows = cur.execute("""
    SELECT name, category, qty, min_qty, expires_on,
           CASE
             WHEN expires_on <= ? THEN 'expiring_soon'
             WHEN qty < min_qty THEN 'low_stock'
             ELSE 'ok'
           END AS status
    FROM items
    ORDER BY status DESC, expires_on ASC
""", (soon,)).fetchall()

items = [
    {"name": r[0], "category": r[1], "qty": r[2], "min_qty": r[3], "expires_on": r[4], "status": r[5]}
    for r in rows
]

with open("status.json", "w") as f:
    json.dump({"updated": today.isoformat(), "items": items}, f, indent=2)

print(f"Audited {len(items)} items -> status.json updated.")
