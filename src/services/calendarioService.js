function generarCalendarioRoundRobin(equipos) {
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
        matches.push({ local, visitante });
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

module.exports = { generarCalendarioRoundRobin };
