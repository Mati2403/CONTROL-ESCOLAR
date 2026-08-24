function calcularGanador(setsA, setsB) {
  const a = Number(setsA);
  const b = Number(setsB);

  if (a > b) return 'A';
  if (b > a) return 'B';
  return null;
}

module.exports = { calcularGanador };
