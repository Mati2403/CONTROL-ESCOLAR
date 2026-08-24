const { run, get, all } = require('./db');

async function createEquipo({ nombre_equipo, jugador1, jugador2 }) {
  const nombre = nombre_equipo || `${jugador1} / ${jugador2}`;
  const result = await run(
    'INSERT INTO EQUIPOS (nombre_equipo, jugador1, jugador2) VALUES (?, ?, ?)',
    [nombre, jugador1, jugador2]
  );
  return get('SELECT * FROM EQUIPOS WHERE id = ?', [result.lastID]);
}

async function listEquipos() {
  return all('SELECT * FROM EQUIPOS ORDER BY id ASC');
}

async function getEquipoById(id) {
  return get('SELECT * FROM EQUIPOS WHERE id = ?', [id]);
}

module.exports = { createEquipo, listEquipos, getEquipoById };
