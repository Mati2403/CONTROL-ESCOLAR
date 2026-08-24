const Equipo = require('../models/Equipo');
const { recalcularPosiciones } = require('../services/posicionesService');

async function generarBrackets(req, res) {
  try {
    const equipos = await Equipo.listEquipos();
    const posiciones = await recalcularPosiciones();

    const ranked = posiciones.length ? posiciones.slice(0, 8) : equipos.slice(0, 8);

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

    const finalWB = [{
      ronda: 'Final WB',
      equipoA: semifinalWB[0].ganador || 'Ganador Semifinal 1',
      equipoB: semifinalWB[1].ganador || 'Ganador Semifinal 2'
    }];

    const loserMatch1 = [{
      ronda: 'Loser Match 1',
      equipoA: 'Perdedor Cuarto 1',
      equipoB: 'Perdedor Cuarto 2'
    }];

    const loserMatch2 = [{
      ronda: 'Loser Match 2',
      equipoA: 'Perdedor Cuarto 3',
      equipoB: 'Perdedor Cuarto 4'
    }];

    const loserFinal = [{
      ronda: 'Loser Final',
      equipoA: loserMatch1[0].ganador || 'Ganador Loser Match 1',
      equipoB: loserMatch2[0].ganador || 'Ganador Loser Match 2'
    }];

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

module.exports = { generarBrackets };
