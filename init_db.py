import sqlite3

conn = sqlite3.connect('zarovizsga.db')
c = conn.cursor()

c.execute('DROP TABLE IF EXISTS users')
c.execute('DROP TABLE IF EXISTS records')

c.execute('''
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

c.execute('''
CREATE TABLE records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT,
    neptun TEXT,
    szak TEXT,

    tantargy TEXT,
    tetel TEXT,

    szak_tanszeki INTEGER,
    szak_kulso INTEGER,
    szak_vegso INTEGER,

    megjegyzes TEXT
)
''')

c.execute("""
INSERT INTO users (username, password)
VALUES ('jegyzo', '1234')
""")

conn.commit()
conn.close()

print('Adatbázis létrehozva.')