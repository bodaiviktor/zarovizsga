const express = require('express');
const cors = require('cors');
const db = require('./db');
const bcrypt = require('bcrypt');
const jwt = require('jsonwebtoken');

const app = express();
app.use(cors());
app.use(express.json());

const JWT_SECRET = process.env.JWT_SECRET || 'devsecret';

// Simple login (for demo: create a user manually or extend)
app.post('/api/auth/login', async (req, res) => {
  const { username, password } = req.body;
  const userRes = await db.query('SELECT * FROM users WHERE username = $1', [username]);
  if (userRes.rowCount === 0) return res.status(401).json({ error: 'Invalid credentials' });
  const user = userRes.rows[0];
  const ok = await bcrypt.compare(password, user.password_hash);
  if (!ok) return res.status(401).json({ error: 'Invalid credentials' });
  const token = jwt.sign({ userId: user.id, role: user.role }, JWT_SECRET, { expiresIn: '8h' });
  res.json({ token, role: user.role });
});

const authMiddleware = (req, res, next) => {
  const auth = req.headers.authorization;
  if (!auth) return res.status(401).json({ error: 'Missing token' });
  const token = auth.split(' ')[1];
  try {
    const payload = jwt.verify(token, JWT_SECRET);
    req.user = payload;
    next();
  } catch (e) { return res.status(401).json({ error: 'Invalid token' }); }
};

app.get('/api/students', authMiddleware, async (req, res) => {
  const q = req.query.q || '';
  const r = await db.query("SELECT id, neptun, first_name, last_name, program FROM students WHERE neptun ILIKE $1 OR first_name ILIKE $1 OR last_name ILIKE $1", [`%${q}%`]);
  res.json(r.rows);
});

app.get('/api/subjects', authMiddleware, async (req, res) => {
  const r = await db.query('SELECT * FROM subjects');
  res.json(r.rows);
});

app.get('/api/subjects/:id/tickets', authMiddleware, async (req, res) => {
  const r = await db.query('SELECT * FROM tickets WHERE subject_id = $1 ORDER BY ord', [req.params.id]);
  res.json(r.rows);
});

app.post('/api/exams', authMiddleware, async (req, res) => {
  const { student_id, subject_id, ticket_id, grade, comment } = req.body;
  if (!student_id || !subject_id || !ticket_id) return res.status(400).json({ error: 'Missing fields' });
  const r = await db.query(
    'INSERT INTO exams (student_id, subject_id, ticket_id, examiner_id, grade, comment) VALUES ($1,$2,$3,$4,$5,$6) RETURNING *',
    [student_id, subject_id, ticket_id, req.user.userId, grade || null, comment || null]
  );
  await db.query('INSERT INTO audit_logs (user_id, action, entity, entity_id, details) VALUES ($1,$2,$3,$4,$5)', [req.user.userId, 'create_exam', 'exams', r.rows[0].id, JSON.stringify(r.rows[0])]);
  res.json(r.rows[0]);
});

const PORT = process.env.PORT || 4000;
app.listen(PORT, () => console.log(`Backend listening on ${PORT}`));
