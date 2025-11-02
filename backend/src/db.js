const { Pool } = require('pg');
const pool = new Pool({ connectionString: process.env.DATABASE_URL || 'postgres://examuser:exampass@localhost:5432/examdb' });
module.exports = { query: (text, params) => pool.query(text, params) };
