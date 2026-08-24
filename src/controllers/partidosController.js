const Partido = require('../models/Partido');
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

    res.json({ message: 'Resultado registrado', partido: actualizado });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
}

module.exports = { listarPartidos, registrarResultado };
