const express = require('express');
const router = express.Router();
const { crearEquipo, listarEquipos } = require('../controllers/equiposController');

router.post('/', crearEquipo);
router.get('/', listarEquipos);

module.exports = router;
