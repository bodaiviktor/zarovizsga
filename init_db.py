import sqlite3, hashlib, os
DB='zarovizsga.db'
if os.path.exists(DB):
    print('DB exists, removing and recreating for fresh demo...')
    os.remove(DB)
conn=sqlite3.connect(DB)
c=conn.cursor()
c.executescript('''
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL
);
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    neptun TEXT,
    name TEXT NOT NULL,
    program TEXT
);
CREATE TABLE exam_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    thesis_internal INTEGER,
    thesis_external INTEGER,
    thesis_final INTEGER,
    subject1 TEXT,
    subject2 TEXT,
    topic1 TEXT,
    topic2 TEXT,
    FOREIGN KEY(student_id) REFERENCES students(id)
);
''')
def hashpw(p): return hashlib.sha256(p.encode()).hexdigest()
users=[('jegyzo','jegyzo123','jegyzo'),('vizsgaztato','vizsga123','teacher')]
for u,p,r in users:
    c.execute('INSERT INTO users (username,password,role) VALUES (?,?,?)',(u,hashpw(p),r))
students=[('ABC123','Kovács Anna','Informatika'),('DEF456','Nagy Béla','Gépészet'),('GHI789','Szabó Csilla','Közgazdaság')]
for neptun,name,prog in students:
    c.execute('INSERT INTO students (neptun,name,program) VALUES (?,?,?)',(neptun,name,prog))
c.execute('INSERT INTO exam_records (student_id) VALUES (1)')
c.execute('INSERT INTO exam_records (student_id) VALUES (2)')
c.execute('INSERT INTO exam_records (student_id) VALUES (3)')
conn.commit()
conn.close()
print('Initialized DB', DB)
