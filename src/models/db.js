const path = require('path');
const sqlite3 = require('sqlite3').verbose();

const dbPath = path.resolve(__dirname, '../../torneo-padel.db');
const db = new sqlite3.Database(dbPath, (err) => {
  if (err) {
    console.error('No se pudo conectar a SQLite:', err.message);
  }
});

function run(sql, params = []) {
  return new Promise((resolve, reject) => {
    db.run(sql, params, function (err) {
      if (err) return reject(err);
      resolve(this);
    });
  });
}

function get(sql, params = []) {
  return new Promise((resolve, reject) => {
    db.get(sql, params, (err, row) => {
      if (err) return reject(err);
      resolve(row);
    });
  });
}

function all(sql, params = []) {
  return new Promise((resolve, reject) => {
    db.all(sql, params, (err, rows) => {
      if (err) return reject(err);
      resolve(rows);
    });
  });
}

async function initDB() {
  await run(`
    CREATE TABLE IF NOT EXISTS EQUIPOS (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      nombre_equipo TEXT NOT NULL,
      jugador1 TEXT NOT NULL,
      jugador2 TEXT NOT NULL
    )
  `);

  await run(`
    CREATE TABLE IF NOT EXISTS PARTIDOS (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      jornada INTEGER NOT NULL,
      equipoA_id INTEGER NOT NULL,
      equipoB_id INTEGER NOT NULL,
      setsA INTEGER DEFAULT 0,
      setsB INTEGER DEFAULT 0,
      juegosA INTEGER DEFAULT 0,
      juegosB INTEGER DEFAULT 0,
      ganador_id INTEGER
    )
  `);

  await run(`
    CREATE TABLE IF NOT EXISTS JORNADAS (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      numero INTEGER NOT NULL,
      fecha TEXT NOT NULL
    )
  `);

  await run(`
    CREATE TABLE IF NOT EXISTS POSICIONES (
      equipo_id INTEGER PRIMARY KEY,
      PJ INTEGER DEFAULT 0,
      PG INTEGER DEFAULT 0,
      PP INTEGER DEFAULT 0,
      puntos INTEGER DEFAULT 0,
      dif_sets INTEGER DEFAULT 0,
      dif_juegos INTEGER DEFAULT 0
    )
  `);

  const equiposBase = await all('SELECT COUNT(*) as count FROM EQUIPOS');
  if (equiposBase[0].count === 0) {
    const equiposIniciales = [
      ['Benny / Asa', 'Benny', 'Asa'],
      ['Rodo / Mario Cortez', 'Rodo', 'Mario Cortez'],
      ['Chris / Beto', 'Chris', 'Beto'],
      ['Fermín / +1', 'Fermín', '+1'],
      ['Mario Fdz / Mauricio', 'Mario Fdz', 'Mauricio']
    ];

    for (const equipo of equiposIniciales) {
      await run('INSERT INTO EQUIPOS (nombre_equipo, jugador1, jugador2) VALUES (?, ?, ?)', equipo);
    }
  }
}

module.exports = { db, run, get, all, initDB };
