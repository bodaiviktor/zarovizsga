from flask import Flask, render_template, redirect, url_for, request, flash, session, g, jsonify
import sqlite3, hashlib, os
APP_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(APP_DIR, 'zarovizsga.db')
app = Flask(__name__)
app.secret_key = 'dev_secret_change_me'
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
def hashpw(p): return hashlib.sha256(p.encode()).hexdigest()
@app.before_request
def load_user():
    g.user = None
    if 'user_id' in session:
        db = get_db()
        u = db.execute('SELECT id,username,role FROM users WHERE id=?',(session['user_id'],)).fetchone()
        g.user = u
@app.route('/')
def index():
    if not g.user:
        return redirect(url_for('login'))
    return redirect(url_for('table_view'))
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        user = db.execute('SELECT * FROM users WHERE username=?',(username,)).fetchone()
        if user and user['password']==hashpw(password):
            session['user_id']=user['id']
            return redirect(url_for('table_view'))
        flash('Hibás felhasználó vagy jelszó','danger')
    return render_template('login.html')
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))
@app.route('/table')
def table_view():
    if not g.user:
        return redirect(url_for('login'))
    db = get_db()
    rows = db.execute('''SELECT er.id as rec_id, s.id as student_id, s.neptun, s.name, s.program,
                        er.thesis_internal, er.thesis_external, er.thesis_final, er.subject1, er.subject2, er.topic1, er.topic2
                        FROM exam_records er JOIN students s ON er.student_id=s.id''').fetchall()
    return render_template('table.html', rows=rows, role=g.user['role'], username=g.user['username'])
@app.route('/api/records', methods=['GET'])
def api_get_records():
    if not g.user: return jsonify({'error':'not auth'}),401
    db=get_db()
    rows = db.execute('''SELECT er.id as rec_id, s.id as student_id, s.neptun, s.name, s.program,
                        er.thesis_internal, er.thesis_external, er.thesis_final, er.subject1, er.subject2, er.topic1, er.topic2
                        FROM exam_records er JOIN students s ON er.student_id=s.id''').fetchall()
    result = [dict(r) for r in rows]
    return jsonify(result)
@app.route('/api/records/<int:rec_id>', methods=['PUT'])
def api_update_record(rec_id):
    if not g.user: return jsonify({'error':'not auth'}),401
    if g.user['role']!='jegyzo':
        return jsonify({'error':'forbidden'}),403
    data = request.json
    allowed = ['thesis_internal','thesis_external','thesis_final','subject1','subject2','topic1','topic2']
    sets = []
    vals = []
    for k in allowed:
        if k in data:
            sets.append(f"{k} = ?")
            vals.append(data[k])
    if not sets:
        return jsonify({'error':'no fields'}),400
    vals.append(rec_id)
    db=get_db()
    db.execute('UPDATE exam_records SET ' + ','.join(sets) + ' WHERE id=?', vals)
    db.commit()
    return jsonify({'ok':True})
if __name__=='__main__':
    app.run(debug=True)
