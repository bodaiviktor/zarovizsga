from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "zarovizsga_secret"

DB_FILE = "zarovizsga.db"

def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

# --- Bejelentkezés ---
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username,password))
        user = cur.fetchone()
        conn.close()

        if user:
            session["username"] = user["username"]
            session["role"] = user["role"]
            return redirect(url_for("table"))
        else:
            return render_template("login.html", error="Hibás felhasználónév vagy jelszó")
    return render_template("login.html")

# --- Táblázat megjelenítés ---
@app.route("/table", methods=["GET", "POST"])
def table():
    if "username" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    cur = conn.cursor()

    if request.method == "POST" and session["role"] == "jegyzo":
        # Mentés
        student_id = request.form["student_id"]
        tanszek = request.form["tanszek"]
        kulso = request.form["kulso"]
        veges = request.form["veges"]
        targy1 = request.form["targy1"]
        targy2 = request.form["targy2"]
        tetel1 = request.form["tetel1"]
        tetel2 = request.form["tetel2"]

        cur.execute("""
            UPDATE students
            SET tanszek=?, kulso=?, veges=?, targy1=?, targy2=?, tetel1=?, tetel2=?
            WHERE id=?
        """, (tanszek, kulso, veges, targy1, targy2, tetel1, tetel2, student_id))
        conn.commit()

    cur.execute("SELECT * FROM students")
    students = cur.fetchall()
    conn.close()

    return render_template("table.html", students=students, role=session["role"])

# --- Kijelentkezés ---
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
