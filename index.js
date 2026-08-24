const express = require('express');
const os = require('os');
const { initDB } = require('./src/models/db');

const equiposRoutes = require('./src/routes/equipos');
const partidosRoutes = require('./src/routes/partidos');
const ligaRoutes = require('./src/routes/liga');
const bracketsRoutes = require('./src/routes/brackets');

const app = express();
const PORT = process.env.PORT || 3000;

function getLocalIp() {
  const interfaces = os.networkInterfaces();
  const candidates = [];

  for (const name of Object.keys(interfaces)) {
    for (const info of interfaces[name] || []) {
      if (info.family === 'IPv4' && !info.internal) {
        candidates.push(info.address);
      }
    }
  }

  return candidates[0] || '127.0.0.1';
}

app.use(express.json());
app.use(express.static('public'));

app.get('/', (req, res) => {
  res.sendFile(require('path').join(__dirname, 'public', 'index.html'));
});

app.get('/api', (req, res) => {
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
    app.listen(PORT, '0.0.0.0', () => {
      const ip = getLocalIp();
      console.log(`Servidor corriendo en http://localhost:${PORT}`);
      console.log(`Accesible desde la red en http://${ip}:${PORT}`);
    });
  })
  .catch((err) => {
    console.error('Error al iniciar la base de datos:', err);
    process.exit(1);
  });
