const { all, run } = require('../models/db');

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

module.exports = { recalcularPosiciones };
