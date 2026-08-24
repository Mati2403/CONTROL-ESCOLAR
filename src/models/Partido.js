const { run, get, all } = require('./db');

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
};
