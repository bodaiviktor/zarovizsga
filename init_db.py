import sqlite3
import os

DB_FILE = "zarovizsga.db"

# Ha létezik régi adatbázis, töröljük (demo célra jó így)
if os.path.exists(DB_FILE):
    os.remove(DB_FILE)

conn = sqlite3.connect(DB_FILE)
c = conn.cursor()

# USERS - jegyző, vizsgáztató
c.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

# HALLGATÓK - itt tároljuk a konkrét vizsgasorokat
c.execute("""
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    szak_tanszeki INTEGER,
    szak_kulso INTEGER,
    szak_vegso INTEGER,
    tantargy1 INTEGER,
    tantargy2 INTEGER,
    tetel1 INTEGER,
    tetel2 INTEGER,
    megjegyzes TEXT
)
""")

# TANTÁRGY LISTA (dropdown)
c.execute("""
CREATE TABLE subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
)
""")

# TÉTEL LISTA (dropdown)
c.execute("""
CREATE TABLE topics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
)
""")

# HALLGATÓ NÉV LISTA (névválasztó dropdownhoz)
c.execute("""
CREATE TABLE student_names (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE
)
""")

# --- FELHASZNÁLÓK FELVÉTELE ---
c.execute("INSERT INTO users (username, password, role) VALUES ('jegyzo', 'jegyzo123', 'jegyzo')")
c.execute("INSERT INTO users (username, password, role) VALUES ('vizsgaztato', 'vizsga123', 'vizsgaztato')")

# --- NÉVLISTA FELTÖLTÉSE ---
name_list = [
    ("Kovács Anna",),
    ("Nagy Béla",),
    ("Szabó Csilla",),
    ("Tóth Gábor",),
    ("Kiss Petra",),
]
c.executemany("INSERT INTO student_names (name) VALUES (?)", name_list)

# --- DEMO HALLGATÓ SOROK (eleinte üres jegyekkel) ---
students = [
    ("Kovács Anna", None, None, None, None, None, None, None, ""),
    ("Nagy Béla",   None, None, None, None, None, None, None, ""),
    ("Szabó Csilla",None, None, None, None, None, None, None, "")
]
c.executemany("""
    INSERT INTO students
    (name, szak_tanszeki, szak_kulso, szak_vegso,
     tantargy1, tantargy2, tetel1, tetel2, megjegyzes)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
""", students)

# --- TANTÁRGYAK FELTÖLTÉSE (5 db) ---
subjects = [
    ("Tantárgy 1",),
    ("Tantárgy 2",),
    ("Tantárgy 3",),
    ("Tantárgy 4",),
    ("Tantárgy 5",)
]
c.executemany("INSERT INTO subjects (name) VALUES (?)", subjects)

# --- TÉTELEK FELTÖLTÉSE (20 db) ---
topics = [(f"Tétel {i}",) for i in range(1, 21)]
c.executemany("INSERT INTO topics (name) VALUES (?)", topics)

conn.commit()
conn.close()

print("Adatbázis kész!")
