import sqlite3

DB_FILE = "zarovizsga.db"

conn = sqlite3.connect(DB_FILE)
cur = conn.cursor()

# --- Users tábla ---
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

# Demo felhasználók
cur.execute("INSERT OR IGNORE INTO users(username,password,role) VALUES ('jegyzo','jegyzo123','jegyzo')")
cur.execute("INSERT OR IGNORE INTO users(username,password,role) VALUES ('vizsgaztato','vizsga123','vizsgaztato')")

# --- Students tábla ---
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    tanszek TEXT,
    kulso TEXT,
    veges TEXT,
    targy1 TEXT,
    targy2 TEXT,
    tetel1 TEXT,
    tetel2 TEXT
)
""")

# Demo hallgatók
students = ["Hallgató 1","Hallgató 2","Hallgató 3"]
for s in students:
    cur.execute("INSERT OR IGNORE INTO students(name,tanszek,kulso,veges,targy1,targy2,tetel1,tetel2) VALUES (?,?,?,?,?,?,?,?)",
                (s,"1","1","1","tantárgy1","tantárgy2","tetel1","tetel2"))

conn.commit()
conn.close()
print("Adatbázis inicializálva!")
