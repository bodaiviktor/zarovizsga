from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

TEXT_FIELDS = [
    'student_name', 'neptun', 'student_id', 'program', 'exam_date',
    'chair_name', 'chair_id',
    *[f'member{i}_{part}' for i in range(1, 9) for part in ('name', 'id')],
    'secretary_name', 'secretary_id',
    'thesis_title', 'supervisor_name', 'supervisor_id',
    'reviewer_name', 'reviewer_id', 'defense_date',
    'subject1_name', 'subject1_grade',
    'subject2_name', 'subject2_grade',
    'defense_grade', 'overall_grade',
    'question1_description', 'question2_description',
    'subject1_result', 'subject2_result',
    'notes', 'diploma_grade'
]

app.secret_key = 'secret123'

DB = 'zarovizsga.db'


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def ensure_schema():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT
        )
    """)

    columns = {
        row["name"]
        for row in conn.execute("PRAGMA table_info(records)").fetchall()
    }

    for field in TEXT_FIELDS:
        if field not in columns:
            conn.execute(
                f'ALTER TABLE records ADD COLUMN "{field}" TEXT'
            )

    conn.execute(
        """
        INSERT OR IGNORE INTO users (username, password)
        VALUES (?, ?)
        """,
        ('jegyzo', generate_password_hash('1234'))
    )

    user = conn.execute(
        'SELECT id, password FROM users WHERE username=?',
        ('jegyzo',)
    ).fetchone()

    if user and not user['password'].startswith(('scrypt:', 'pbkdf2:')):
        hashed_password = generate_password_hash(user['password'])

        conn.execute(
            'UPDATE users SET password=? WHERE id=?',
            (hashed_password, user['id'])
        )

    conn.commit()
    conn.close()
ensure_schema()


@app.route('/')
def index():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():

    error = None

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = get_db()

        user = conn.execute(
            'SELECT * FROM users WHERE username=?',
            (username,)
        ).fetchone()

        conn.close()

        if user and check_password_hash(user['password'], password):
            session['user'] = user['username']
            return redirect(url_for('form'))
        else:
            error = 'Hibás belépési adatok'


    return render_template('login.html', error=error)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))



@app.route('/form', methods=['GET', 'POST'])
def form():
    if 'user' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        data = {
            field: request.form.get(field, '').strip()
            for field in TEXT_FIELDS
        }

        conn = get_db()
        draft_id = session.get('draft_record_id')

        if draft_id:
            existing = conn.execute(
                'SELECT id FROM records WHERE id=?',
                (draft_id,)
            ).fetchone()
        else:
            existing = None

        if existing:
            assignments = ', '.join(
                f'"{field}"=?' for field in TEXT_FIELDS
            )
            conn.execute(
                f'UPDATE records SET {assignments} WHERE id=?',
                [data[field] for field in TEXT_FIELDS] + [draft_id]
            )
            rec_id = draft_id
        else:
            columns = ', '.join(
                f'"{field}"' for field in TEXT_FIELDS
            )
            placeholders = ', '.join(
                '?' for _ in TEXT_FIELDS
            )
            cursor = conn.execute(
                f'INSERT INTO records ({columns}) '
                f'VALUES ({placeholders})',
                [data[field] for field in TEXT_FIELDS]
            )
            rec_id = cursor.lastrowid
            session['draft_record_id'] = rec_id

        conn.commit()
        conn.close()

        return redirect(url_for('print_record', rec_id=rec_id))

    draft_id = session.get('draft_record_id')
    fields = {}

    if draft_id:
        conn = get_db()
        record = conn.execute(
            'SELECT * FROM records WHERE id=?',
            (draft_id,)
        ).fetchone()
        conn.close()

        if record:
            fields = dict(record)

    return render_template('form.html', fields=fields)


@app.route('/print/<int:rec_id>')
def print_record(rec_id):

    if 'user' not in session:
        return redirect(url_for('login'))

    conn = get_db()

    record = conn.execute(
        'SELECT * FROM records WHERE id=?',
        (rec_id,)
    ).fetchone()

    conn.close()

    if record is None:
        return "A keresett jegyzőkönyv nem található.", 404

    return render_template('print.html', r=record)


if __name__ == '__main__':
    app.run(debug=True)