from flask import Flask, render_template, request, redirect, url_for, session, g, jsonify
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "zarovizsga.db")

app = Flask(__name__)
app.secret_key = "nagyon_titkos_valami"  # maradhat így is


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.before_request
def load_user():
    g.user = None
    if "user_id" in session:
        db = get_db()
        user = db.execute(
            "SELECT id, username, role FROM users WHERE id = ?",
            (session["user_id"],)
        ).fetchone()
        g.user = user


@app.route("/")
def index():
    if g.user:
        return redirect(url_for("table_view"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            (username, password)
        ).fetchone()

        if user:
            session["user_id"] = user["id"]
            return redirect(url_for("table_view"))
        else:
            return render_template("login.html", error="Hibás felhasználónév vagy jelszó.")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/table")
def table_view():
    if not g.user:
        return redirect(url_for("login"))

    db = get_db()

    # Hallgatók – vizsgasorok
    students = db.execute("""
        SELECT id, name,
               szak_tanszeki, szak_kulso, szak_vegso,
               tantargy1, tantargy2,
               tetel1, tetel2,
               megjegyzes
        FROM students
        ORDER BY id
    """).fetchall()

    # Névlista (választható nevek)
    name_options = db.execute("""
        SELECT name FROM student_names ORDER BY name
    """).fetchall()

    # Tantárgyak
    subjects = db.execute("""
        SELECT id, name FROM subjects ORDER BY id
    """).fetchall()

    # Tételek
    topics = db.execute("""
        SELECT id, name FROM topics ORDER BY id
    """).fetchall()

    # id -> név map vizsgáztatónak (tantárgy/tétel)
    subject_map = {s["id"]: s["name"] for s in subjects}
    topic_map = {t["id"]: t["name"] for t in topics}

    return render_template(
        "table.html",
        students=students,
        name_options=name_options,
        subjects=subjects,
        topics=topics,
        subject_map=subject_map,
        topic_map=topic_map,
        username=g.user["username"],
        user_role=g.user["role"]
    )


@app.route("/save", methods=["POST"])
def save():
    if not g.user:
        return jsonify({"error": "not_authenticated"}), 401
    if g.user["role"] != "jegyzo":
        return jsonify({"error": "forbidden"}), 403

    data = request.get_json(silent=True) or {}
    student_id = data.get("id")
    fields = data.get("fields", {})

    if not student_id or not fields:
        return jsonify({"error": "missing_data"}), 400

    # Megengedett mezők és típusuk
    field_types = {
        "name": "text",
        "szak_tanszeki": "int",
        "szak_kulso": "int",
        "szak_vegso": "int",
        "tantargy1": "int",
        "tantargy2": "int",
        "tetel1": "int",
        "tetel2": "int",
        "megjegyzes": "text"
    }

    sets = []
    values = []

    for field, value in fields.items():
        if field not in field_types:
            continue

        ftype = field_types[field]

        if value in ("", None):
            db_val = None
        else:
            if ftype == "int":
                try:
                    db_val = int(value)
                except ValueError:
                    return jsonify({"error": f"invalid int value for {field}"}), 400
            else:
                db_val = str(value)

        sets.append(f"{field} = ?")
        values.append(db_val)

    if not sets:
        return jsonify({"error": "no_valid_fields"}), 400

    values.append(student_id)

    db = get_db()
    db.execute(
        f"UPDATE students SET {', '.join(sets)} WHERE id = ?",
        values
    )
    db.commit()

    return jsonify({"status": "ok"})


@app.route("/add-student", methods=["POST"])
def add_student():
    if not g.user:
        return redirect(url_for("login"))
    if g.user["role"] != "jegyzo":
        return redirect(url_for("table_view"))

    db = get_db()
    # új sor, üres adatokkal
    db.execute("""
        INSERT INTO students
        (name, szak_tanszeki, szak_kulso, szak_vegso,
         tantargy1, tantargy2, tetel1, tetel2, megjegyzes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, ("", None, None, None, None, None, None, None, ""))
    db.commit()

    return redirect(url_for("table_view"))


if __name__ == "__main__":
    app.run(debug=True)
