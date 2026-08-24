const express = require('express');
const router = express.Router();
const { generarLiga, listarPosiciones } = require('../controllers/ligaController');

router.get('/generar', generarLiga);
router.get('/posiciones', listarPosiciones);

module.exports = router;
