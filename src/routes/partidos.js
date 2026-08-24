const express = require('express');
const router = express.Router();
const { listarPartidos, registrarResultado } = require('../controllers/partidosController');

router.get('/', listarPartidos);
router.post('/:id/resultado', registrarResultado);

module.exports = router;
