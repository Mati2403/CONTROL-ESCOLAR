{
  "name": "torneo-padel",
  "version": "1.0.0",
  "description": "Sistema de torneo de pádel tipo liga y doble eliminación",
  "main": "index.js",
  "scripts": {
    "start": "node index.js",
    "dev": "nodemon index.js"
  },
  "dependencies": {
    "express": "^4.19.0",
    "sqlite3": "^5.0.1"
  },
  "devDependencies": {
    "nodemon": "^3.2.0"
  }
}const express = require('express');
const { initDB } = require('./src/models/db');

const equiposRoutes = require('./src/routes/equipos');
const partidosRoutes = require('./src/routes/partidos');
const ligaRoutes = require('./src/routes/liga');
const bracketsRoutes = require('./src/routes/brackets');

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());

app.get('/', (req, res) => {
  res.json({
    message: 'API de torneo de pádel lista',
    endpoints: [
      'POST /equipos',
      'GET /equipos',
      'GET /liga/generar',
      'GET /liga/posiciones',
      'POST /partidos/:id/resultado',
      'GET /brackets/generar'
    ]
  });
});

app.use('/equipos', equiposRoutes);
app.use('/partidos', partidosRoutes);
app.use('/liga', ligaRoutes);
app.use('/brackets', bracketsRoutes);

initDB()
  .then(() => {
    app.listen(PORT, () => {
      console.log(`Servidor corriendo en http://localhost:${PORT}`);
    });
  })
  .catch((err) => {
    console.error('Error al iniciar la base de datos:', err);
    process.exit(1);
  });const path = require('path');
const sqlite3 = require('sqlite3').verbose();

const dbPath = path.resolve(__dirname, '../../torneo-padel.db');
const db = new sqlite3.Database(dbPath, (err) => {
  if (err) {
    console.error('No se pudo conectar a SQLite:', err.message);
  } else {
    console.log('Conectado a SQLite');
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
}

module.exports = {
  db,
  run,
  get,
  all,
  initDB
};const { run, get, all } = require('./db');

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

module.exports = {
  createEquipo,
  listEquipos,
  getEquipoById
};const { run, get, all } = require('./db');

async function createPartido({
  jornada,
  equipoA_id,
  equipoB_id,
  setsA = 0,
  setsB = 0,
  juegosA = 0,
  juegosB = 0,
  ganador_id = null
}) {
  const result = await run(
    `INSERT INTO PARTIDOS (jornada, equipoA_id, equipoB_id, setsA, setsB, juegosA, juegosB, ganador_id)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
    [jornada, equipoA_id, equipoB_id, setsA, setsB, juegosA, juegosB, ganador_id]
  );

  return get('SELECT * FROM PARTIDOS WHERE id = ?', [result.lastID]);
}

async function listPartidos() {
  return all('SELECT * FROM PARTIDOS ORDER BY jornada ASC, id ASC');
}

async function getPartidoById(id) {
  return get('SELECT * FROM PARTIDOS WHERE id = ?', [id]);
}

async function updatePartidoResultado(id, data) {
  const partidoActual = await getPartidoById(id);
  if (!partidoActual) return null;

  const setsA = Number(data.setsA);
  const setsB = Number(data.setsB);
  const juegosA = Number(data.juegosA);
  const juegosB = Number(data.juegosB);

  let ganador_id = null;
  if (setsA > setsB) ganador_id = partidoActual.equipoA_id;
  if (setsB > setsA) ganador_id = partidoActual.equipoB_id;

  await run(
    `UPDATE PARTIDOS
     SET setsA = ?, setsB = ?, juegosA = ?, juegosB = ?, ganador_id = ?
     WHERE id = ?`,
    [setsA, setsB, juegosA, juegosB, ganador_id, id]
  );

  return getPartidoById(id);
}

module.exports = {
  createPartido,
  listPartidos,
  getPartidoById,
  updatePartidoResultado
};const { run, get, all } = require('./db');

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

module.exports = {
  createJornada,
  listJornadas
};function generarCalendarioRoundRobin(equipos) {
  const teams = equipos.map((equipo) => ({
    id: equipo.id,
    nombre: equipo.nombre_equipo
  }));

  if (teams.length % 2 === 1) {
    teams.push({ id: null, nombre: 'BYE' });
  }

  const rounds = [];
  let rotation = [...teams];
  const totalRounds = teams.length - 1;

  for (let round = 0; round < totalRounds; round++) {
    const matches = [];

    for (let i = 0; i < rotation.length / 2; i++) {
      const local = rotation[i];
      const visitante = rotation[rotation.length - 1 - i];

      if (local.id !== null && visitante.id !== null) {
        matches.push({
          local,
          visitante
        });
      }
    }

    rounds.push(matches);

    rotation = [
      rotation[0],
      rotation[rotation.length - 1],
      ...rotation.slice(1, -1)
    ];
  }

  return rounds;
}

module.exports = {
  generarCalendarioRoundRobin
};function calcularGanador(setsA, setsB) {
  const a = Number(setsA);
  const b = Number(setsB);

  if (a > b) return 'A';
  if (b > a) return 'B';
  return null;
}

module.exports = {
  calcularGanador
};const { all, run } = require('../models/db');

async function recalcularPosiciones() {
  await run('DELETE FROM POSICIONES');

  const equipos = await all('SELECT id, nombre_equipo FROM EQUIPOS ORDER BY id ASC');

  for (const equipo of equipos) {
    const partidos = await all(
      'SELECT * FROM PARTIDOS WHERE equipoA_id = ? OR equipoB_id = ?',
      [equipo.id, equipo.id]
    );

    let PJ = 0;
    let PG = 0;
    let PP = 0;
    let puntos = 0;
    let dif_sets = 0;
    let dif_juegos = 0;

    for (const partido of partidos) {
      if (!partido.ganador_id) continue;

      PJ += 1;

      if (partido.ganador_id === equipo.id) {
        PG += 1;
        puntos += 2;
      } else {
        PP += 1;
        puntos += 1;
      }

      if (partido.equipoA_id === equipo.id) {
        dif_sets += partido.setsA - partido.setsB;
        dif_juegos += partido.juegosA - partido.juegosB;
      } else if (partido.equipoB_id === equipo.id) {
        dif_sets += partido.setsB - partido.setsA;
        dif_juegos += partido.juegosB - partido.juegosA;
      }
    }

    await run(
      `INSERT INTO POSICIONES (equipo_id, PJ, PG, PP, puntos, dif_sets, dif_juegos)
       VALUES (?, ?, ?, ?, ?, ?, ?)`,
      [equipo.id, PJ, PG, PP, puntos, dif_sets, dif_juegos]
    );
  }

  return all(`
    SELECT p.*, e.nombre_equipo
    FROM POSICIONES p
    JOIN EQUIPOS e ON e.id = p.equipo_id
    ORDER BY puntos DESC, dif_sets DESC, dif_juegos DESC, PG DESC, PJ ASC
  `);
}

module.exports = {
  recalcularPosiciones
};const Equipo = require('../models/Equipo');

async function crearEquipo(req, res) {
  try {
    const { jugador1, jugador2, nombre_equipo } = req.body;

    if (!jugador1 || !jugador2) {
      return res.status(400).json({ error: 'Se requieren jugador1 y jugador2' });
    }

    const equipo = await Equipo.createEquipo({
      nombre_equipo,
      jugador1,
      jugador2
    });

    res.status(201).json({ message: 'Equipo registrado', equipo });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
}

async function listarEquipos(req, res) {
  try {
    const equipos = await Equipo.listEquipos();
    res.json(equipos);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
}

module.exports = {
  crearEquipo,
  listarEquipos
};const Partido = require('../models/Partido');
const { recalcularPosiciones } = require('../services/posicionesService');

async function listarPartidos(req, res) {
  try {
    const partidos = await Partido.listPartidos();
    res.json(partidos);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
}

async function registrarResultado(req, res) {
  try {
    const partido = await Partido.getPartidoById(req.params.id);
    if (!partido) {
      return res.status(404).json({ error: 'Partido no encontrado' });
    }

    const { setsA, setsB, juegosA, juegosB } = req.body;

    const actualizado = await Partido.updatePartidoResultado(req.params.id, {
      setsA,
      setsB,
      juegosA,
      juegosB
    });

    await recalcularPosiciones();

    res.json({
      message: 'Resultado registrado',
      partido: actualizado
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
}

module.exports = {
  listarPartidos,
  registrarResultado
};const { run } = require('../models/db');
const Equipo = require('../models/Equipo');
const Jornada = require('../models/Jornada');
const Partido = require('../models/Partido');
const { generarCalendarioRoundRobin } = require('../services/calendarioService');
const { recalcularPosiciones } = require('../services/posicionesService');

async function generarLiga(req, res) {
  try {
    const equipos = await Equipo.listEquipos();

    if (equipos.length < 2) {
      return res.status(400).json({ error: 'Se necesitan al menos 2 equipos' });
    }

    await run('DELETE FROM PARTIDOS');
    await run('DELETE FROM JORNADAS');
    await run('DELETE FROM POSICIONES');

    const calendario = generarCalendarioRoundRobin(equipos);
    const jornadasGeneradas = [];

    for (let i = 0; i < calendario.length; i++) {
      const numero = i + 1;
      const jornada = await Jornada.createJornada(numero, new Date().toISOString());
      jornadasGeneradas.push(jornada);

      for (const partido of calendario[i]) {
        await Partido.createPartido({
          jornada: numero,
          equipoA_id: partido.local.id,
          equipoB_id: partido.visitante.id,
          setsA: 0,
          setsB: 0,
          juegosA: 0,
          juegosB: 0,
          ganador_id: null
        });
      }
    }

    await recalcularPosiciones();

    res.json({
      message: 'Liga generada correctamente',
      jornadas: jornadasGeneradas,
      partidos: await Partido.listPartidos()
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
}

async function listarPosiciones(req, res) {
  try {
    const posiciones = await recalcularPosiciones();
    res.json(posiciones);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
}

module.exports = {
  generarLiga,
  listarPosiciones
};const Equipo = require('../models/Equipo');
const { recalcularPosiciones } = require('../services/posicionesService');

async function generarBrackets(req, res) {
  try {
    const equipos = await Equipo.listEquipos();
    const posiciones = await recalcularPosiciones();

    const ranked = posiciones.length
      ? posiciones.slice(0, 8)
      : equipos.slice(0, 8);

    const cuartos = [];

    for (let i = 0; i < 4; i++) {
      const equipoA = ranked[i * 2];
      const equipoB = ranked[i * 2 + 1];

      cuartos.push({
        ronda: 'Cuartos',
        equipoA: equipoA ? equipoA.nombre_equipo || equipoA.nombre : 'TBD',
        equipoB: equipoB ? equipoB.nombre_equipo || equipoB.nombre : 'TBD',
        ganador: null
      });
    }

    const semifinalWB = [
      {
        ronda: 'Semifinal WB',
        equipoA: cuartos[0].ganador || 'Ganador Cuarto 1',
        equipoB: cuartos[1].ganador || 'Ganador Cuarto 2'
      },
      {
        ronda: 'Semifinal WB',
        equipoA: cuartos[2].ganador || 'Ganador Cuarto 3',
        equipoB: cuartos[3].ganador || 'Ganador Cuarto 4'
      }
    ];

    const finalWB = [
      {
        ronda: 'Final WB',
        equipoA: semifinalWB[0].ganador || 'Ganador Semifinal 1',
        equipoB: semifinalWB[1].ganador || 'Ganador Semifinal 2'
      }
    ];

    const loserMatch1 = [
      {
        ronda: 'Loser Match 1',
        equipoA: 'Perdedor Cuarto 1',
        equipoB: 'Perdedor Cuarto 2'
      }
    ];

    const loserMatch2 = [
      {
        ronda: 'Loser Match 2',
        equipoA: 'Perdedor Cuarto 3',
        equipoB: 'Perdedor Cuarto 4'
      }
    ];

    const loserFinal = [
      {
        ronda: 'Loser Final',
        equipoA: loserMatch1[0].ganador || 'Ganador Loser Match 1',
        equipoB: loserMatch2[0].ganador || 'Ganador Loser Match 2'
      }
    ];

    const granFinal = {
      ronda: 'Gran Final',
      equipoA: finalWB[0].ganador || 'Ganador WB',
      equipoB: loserFinal[0].ganador || 'Ganador LB',
      resetPossible: true,
      nota: 'Si el LB gana el primer partido, se disputa un Final Reset'
    };

    res.json({
      titulo: 'Doble eliminación',
      cuartos,
      semifinalWB,
      finalWB,
      loserMatch1,
      loserMatch2,
      loserFinal,
      granFinal
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
}

module.exports = {
  generarBrackets
};const express = require('express');
const router = express.Router();
const { crearEquipo, listarEquipos } = require('../controllers/equiposController');

router.post('/', crearEquipo);
router.get('/', listarEquipos);

module.exports = router;const express = require('express');
const router = express.Router();
const { listarPartidos, registrarResultado } = require('../controllers/partidosController');

router.get('/', listarPartidos);
router.post('/:id/resultado', registrarResultado);

module.exports = router;const express = require('express');
const router = express.Router();
const { generarLiga, listarPosiciones } = require('../controllers/ligaController');

router.get('/generar', generarLiga);
router.get('/posiciones', listarPosiciones);

module.exports = router;const express = require('express');
const router = express.Router();
const { generarBrackets } = require('../controllers/bracketsController');

router.get('/generar', generarBrackets);

module.exports = router;npm install
npm start/partidos/:id/resultado