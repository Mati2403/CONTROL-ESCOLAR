const express = require('express');
const router = express.Router();
const { generarBrackets } = require('../controllers/bracketsController');

router.get('/generar', generarBrackets);

module.exports = router;
