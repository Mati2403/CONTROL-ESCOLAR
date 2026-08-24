const { run, get, all } = require('./db');

async function createJornada(numero, fecha) {
  const result = await run(
    'INSERT INTO JORNADAS (numero, fecha) VALUES (?, ?)',
    [numero, fecha]
  );
  return get('SELECT * FROM JORNADAS WHERE id = ?', [result.lastID]);
}

async function listJornadas() {
  return all('SELECT * FROM JORNADAS ORDER BY numero ASC');
}

module.exports = { createJornada, listJornadas };
