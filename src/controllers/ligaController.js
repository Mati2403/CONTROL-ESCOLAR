const { run } = require('../models/db');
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

module.exports = { generarLiga, listarPosiciones };
