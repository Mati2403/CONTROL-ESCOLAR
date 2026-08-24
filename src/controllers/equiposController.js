const Equipo = require('../models/Equipo');

async function crearEquipo(req, res) {
  try {
    const { jugador1, jugador2, nombre_equipo } = req.body;

    if (!jugador1 || !jugador2) {
      return res.status(400).json({ error: 'Se requieren jugador1 y jugador2' });
    }

    const equipo = await Equipo.createEquipo({ nombre_equipo, jugador1, jugador2 });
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

module.exports = { crearEquipo, listarEquipos };
