# ESTE ARCHIVO CONTIENE HTML + JS; renombrar a .html para evitar que Pylance lo trate como Python.
if False:
    r'''
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>CONTROL ESCOLAR D.E.S - Control Escolar Universitario</title>
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Chart.js CDN for statistics -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <!-- SheetJS (xlsx) CDN for real Excel import and export -->
  <script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>
  <!-- FontInter -->
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: { sans: ['Inter', 'sans-serif'] },
          colors: {
            brand: {
              50: '#eef2ff',
              100: '#e0e7ff',
              500: '#6366f1',
              600: '#4f46e5',
              700: '#4338ca',
              800: '#3730a3',
              900: '#312e81',
            }
          }
        }
      }
    }
  </script>
  <style>
    body { font-family: 'Inter', sans-serif; }
    .animate-fade-in { animation: fadeIn 0.25s ease-in-out; }
    @keyframes fadeIn { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }
  </style>
</head>
<body class="bg-slate-100 min-h-screen text-slate-800 flex flex-col justify-between">

  <!-- Top Navigation Header -->
  <header class="bg-white border-b border-slate-200 sticky top-0 z-30 shadow-xs">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-16">
        
        <!-- Branding -->
        <div class="flex items-center space-x-3">
          <div class="bg-brand-600 text-white p-2.5 rounded-2xl shadow-md">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 14l9-5-9-5-9 5 9 5z"/>
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 14l6.16-3.422a12.083 12.083 0 01.665 6.479A11.952 11.952 0 0112 20.055a11.952 11.952 0 01-6.824-2.998 12.078 12.078 0 01.665-6.479L12 14z"/>
            </svg>
          </div>
          <div>
            <h1 class="text-lg font-bold text-slate-900 leading-none">CONTROL ESCOLAR <span class="text-brand-600">D.E.S</span></h1>
            <p class="text-xs text-slate-500 font-medium mt-0.5">Control Escolar Universitario — Educación Superior</p>
          </div>
        </div>

        <!-- Global Quick Info & Date Selector -->
        <div class="flex items-center space-x-3">
          <div class="hidden md:flex items-center space-x-2 bg-slate-100 px-3 py-1.5 rounded-xl border border-slate-200">
            <span class="text-xs font-semibold text-slate-600">Ciclo:</span>
            <span class="text-xs font-bold text-brand-700 bg-brand-50 px-2 py-0.5 rounded-lg border border-brand-100">AGO - DIC 2026</span>
          </div>
          
          <div class="flex items-center space-x-2 bg-slate-50 p-1 rounded-xl border border-slate-200">
            <span class="text-xs text-slate-500 font-medium pl-2 hidden sm:inline">Fecha:</span>
            <input type="date" id="inputFechaGlobal" onchange="actualizarFechaGlobal(this.value)" class="bg-white border border-slate-300 text-slate-800 text-xs font-semibold rounded-lg px-2.5 py-1 focus:ring-2 focus:ring-brand-500 focus:outline-none">
          </div>
        </div>

      </div>
    </div>
  </header>

  <!-- Navigation Tabs Bar -->
  <div class="bg-white border-b border-slate-200 shadow-2xs">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <nav class="flex space-x-2 overflow-x-auto py-2 scrollbar-none" id="navTabs">
      <button onclick="cambiarTab('tabPaseLista')" id="btnTabPaseLista" class="tab-btn active px-4 py-2 rounded-xl text-xs font-bold transition flex items-center space-x-2 bg-brand-600 text-white shadow-xs">
        <span>Pase de Lista</span>
      </button>
      <button onclick="cambiarTab('tabEstadisticas')" id="btnTabEstadisticas" class="tab-btn px-4 py-2 rounded-xl text-xs font-bold transition flex items-center space-x-2 text-slate-600 hover:bg-slate-100">
        <span>Estadísticas & Analytics</span>
      </button>
      <button onclick="cambiarTab('tabAlumnos')" id="btnTabAlumnos" class="tab-btn px-4 py-2 rounded-xl text-xs font-bold transition flex items-center space-x-2 text-slate-600 hover:bg-slate-100">
        <span>Alumnos & Cambios de Grupo</span>
      </button>
      <button onclick="cambiarTab('tabImportar')" id="btnTabImportar" class="tab-btn px-4 py-2 rounded-xl text-xs font-bold transition flex items-center space-x-2 text-slate-600 hover:bg-slate-100">
        <span>Importar Excel / Sheets</span>
      </button>
      <button onclick="cambiarTab('tabHistorial')" id="btnTabHistorial" class="tab-btn px-4 py-2 rounded-xl text-xs font-bold transition flex items-center space-x-2 text-slate-600 hover:bg-slate-100">
        <span>Historial de Cambios</span>
      </button>
      <button onclick="cambiarTab('tabBajas')" id="btnTabBajas" class="tab-btn px-4 py-2 rounded-xl text-xs font-bold transition flex items-center space-x-2 text-slate-600 hover:bg-slate-100">
        <span>Alumnos en Baja</span>
      </button>
      <button onclick="cambiarTab('tabKardex')" id="btnTabKardex" class="tab-btn px-4 py-2 rounded-xl text-xs font-bold transition flex items-center space-x-2 text-slate-600 hover:bg-slate-100">
        <span>Expediente / Kardex</span>
      </button>
      </nav>
    </div>
  </div>

  <!-- Main Body Content -->
  <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 flex-grow w-full">

    <!-- Toast Notification Container -->
    <div id="toastNotification" class="hidden fixed bottom-5 right-5 z-50 bg-slate-900 text-white px-5 py-3 rounded-2xl shadow-2xl flex items-center space-x-3 text-xs font-medium animate-fade-in border border-slate-700">
      <span id="toastIcon">✅</span>
      <span id="toastMessage">Operación realizada con éxito</span>
    </div>

    <!-- SECTION 1: PASE DE LISTA -->
    <section id="tabPaseLista" class="tab-content animate-fade-in space-y-6">
      
      <!-- Filter Bar -->
      <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs flex flex-col md:flex-row gap-4 items-center justify-between">
        <div class="w-full md:w-auto flex flex-col sm:flex-row gap-3 items-center">
          
          <div class="w-full sm:w-auto">
            <label class="block text-3xs uppercase tracking-wider font-bold text-slate-400 mb-1">Programa Educativo / Carrera</label>
            <select id="selectCarreraPase" onchange="filtrarGruposPaseLista()" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold focus:ring-brand-500 focus:border-brand-500">
              <option value="TODAS">Todas las Carreras</option>
              <option value="LOG">Lic. en Logística</option>
              <option value="DS">Ing. en Desarrollo Sustentable</option>
              <option value="SI">Ing. en Seguridad Informática</option>
            </select>
          </div>

          <div class="w-full sm:w-auto">
            <label class="block text-3xs uppercase tracking-wider font-bold text-slate-400 mb-1">Grupo / Semestre</label>
            <div class="flex items-center space-x-2">
              <select id="selectGrupoPase" onchange="cargarTablaPaseLista()" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold focus:ring-brand-500 focus:border-brand-500">
                <!-- JS populated -->
              </select>
              <button onclick="editarGrupoPase()" title="Editar grupo/semestre" class="px-2 py-2 bg-slate-50 border border-slate-300 rounded-xl text-xs hover:bg-slate-100" aria-label="Editar grupo">
                ✏️
              </button>
            </div>
          </div>

        </div>

        <!-- Quick Actions -->
        <div class="w-full md:w-auto flex items-center justify-end space-x-2 pt-2 md:pt-0 border-t md:border-t-0 border-slate-100">
          <button onclick="marcarTodos('presente')" class="px-3 py-2 bg-emerald-50 text-emerald-700 hover:bg-emerald-100 border border-emerald-200 font-bold text-xs rounded-xl transition">
            Todos Presentes
          </button>
          <button onclick="marcarTodos('falta')" class="px-3 py-2 bg-rose-50 text-rose-700 hover:bg-rose-100 border border-rose-200 font-bold text-xs rounded-xl transition">
            Todos Falta
          </button>
          <button onclick="guardarAsistencias()" class="px-4 py-2 bg-brand-600 hover:bg-brand-700 text-white font-bold text-xs rounded-xl shadow-xs transition flex items-center space-x-1.5">
            <span>Guardar Lista</span>
          </button>
        </div>
      </div>

      <!-- Attendance Table -->
      <div class="bg-white rounded-2xl border border-slate-200 shadow-xs overflow-hidden">
        <div class="px-5 py-4 bg-slate-50 border-b border-slate-200 flex items-center justify-between">
          <div>
            <h2 class="text-sm font-bold text-slate-800" id="tituloPaseLista">Pase de Lista de Grupo</h2>
            <p class="text-xs text-slate-500" id="subtituloPaseLista">Selecciona el estado de asistencia para cada estudiante.</p>
          </div>
          <span id="badgeTotalAlumnosLista" class="bg-brand-100 text-brand-800 text-xs font-bold px-3 py-1 rounded-full border border-brand-200">
            0 Alumnos
          </span>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse">
            <thead>
              <tr class="border-b border-slate-200 bg-slate-100/70 text-slate-500 text-3xs uppercase font-bold tracking-wider">
                <th class="p-4">Matrícula</th>
                <th class="p-4">Nombre del Alumno(a)</th>
                <th class="p-4">Sexo</th>
                <th class="p-4">Grupo Actual</th>
                <th class="p-4 text-center">Estado de Asistencia</th>
                <th class="p-4">Observación / Justificación</th>
              </tr>
            </thead>
            <tbody id="tbodyPaseLista" class="divide-y divide-slate-100 text-xs">
              <!-- JS Populated -->
            </tbody>
          </table>
        </div>
      </div>

    </section>

    <!-- SECTION 2: ESTADÍSTICAS & ANALYTICS -->
    <section id="tabEstadisticas" class="tab-content hidden animate-fade-in space-y-6">
      <!-- NEW: Attendance by Day (Groups x Gender) -->
      <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs">
        <div class="flex items-center justify-between mb-4">
          <div>
            <h3 class="text-sm font-bold text-slate-900">Asistencia por Día — Desglose por Grupo y Sexo</h3>
            <p class="text-3xs text-slate-500">Selecciona una fecha para ver el conteo y lista de asistentes divididos entre Hombres y Mujeres por cada grupo.</p>
          </div>
          <div class="flex items-center space-x-2">
            <input type="date" id="inputFechaEstadisticas" class="bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2 font-semibold" value="" />
            <button onclick="renderEstadisticasAsistenciaPorDia(document.getElementById('inputFechaEstadisticas').value || APP_STATE.fechaSeleccionada)" class="px-3 py-2 bg-brand-600 text-white rounded-xl text-xs font-bold">Actualizar</button>
          </div>
        </div>

        <div id="estadisticasAsistenciaPorDia" class="space-y-4">
          <!-- JS will populate per-group attendance breakdown here -->
        </div>
      </div>
      
      <!-- Metrics Cards -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-4">
        
        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs flex items-center justify-between">
          <div>
            <p class="text-xs font-semibold text-slate-500">Asistencia Global</p>
            <h3 class="text-2xl font-extrabold text-slate-900 mt-1" id="kpiPromedioGlobal">0%</h3>
            <span class="text-3xs text-emerald-600 font-bold bg-emerald-50 px-2 py-0.5 rounded-md mt-2 inline-block">Métrica General</span>
          </div>
          <div class="w-12 h-12 bg-emerald-50 text-emerald-600 rounded-2xl flex items-center justify-center text-xl font-bold">
           
          </div>
        </div>

        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs flex items-center justify-between">
          <div>
            <p class="text-xs font-semibold text-slate-500">Total Alumnos</p>
            <h3 class="text-2xl font-extrabold text-slate-900 mt-1" id="kpiTotalAlumnosActivos">0</h3>
            <span class="text-3xs text-brand-600 font-bold bg-brand-50 px-2 py-0.5 rounded-md mt-2 inline-block">Matrícula Activa</span>
          </div>
          <div class="w-12 h-12 bg-brand-50 text-brand-600 rounded-2xl flex items-center justify-center text-xl font-bold">
            👥
          </div>
        </div>

        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs flex items-center justify-between">
          <div>
            <p class="text-xs font-semibold text-slate-500">Hombres (H)</p>
            <h3 class="text-2xl font-extrabold text-blue-600 mt-1" id="kpiTotalHombres">0</h3>
            <span class="text-3xs text-blue-700 font-bold bg-blue-50 px-2 py-0.5 rounded-md mt-2 inline-block" id="kpiPctHombres">0% del Total</span>
          </div>
          <div class="w-12 h-12 bg-blue-50 text-blue-600 rounded-2xl flex items-center justify-center text-xl font-bold">
            👨
          </div>
        </div>

        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs flex items-center justify-between">
          <div>
            <p class="text-xs font-semibold text-slate-500">Mujeres (M)</p>
            <h3 class="text-2xl font-extrabold text-purple-600 mt-1" id="kpiTotalMujeres">0</h3>
            <span class="text-3xs text-purple-700 font-bold bg-purple-50 px-2 py-0.5 rounded-md mt-2 inline-block" id="kpiPctMujeres">0% del Total</span>
          </div>
          <div class="w-12 h-12 bg-purple-50 text-purple-600 rounded-2xl flex items-center justify-center text-xl font-bold">
            👩
          </div>
        </div>

        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs flex items-center justify-between">
          <div>
            <p class="text-xs font-semibold text-slate-500">Alumnos en Riesgo</p>
            <h3 class="text-2xl font-extrabold text-amber-600 mt-1" id="kpiAlumnosRiesgo">0</h3>
            <span class="text-3xs text-amber-700 font-bold bg-amber-50 px-2 py-0.5 rounded-md mt-2 inline-block">&lt;80% Asistencia</span>
          </div>
          <div class="w-12 h-12 bg-amber-50 text-amber-600 rounded-2xl flex items-center justify-center text-xl font-bold">
            🚨
          </div>
        </div>

      </div>

      <!-- Charts Row -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        
        <!-- Bar Chart: Carreras -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs">
          <div class="flex items-center justify-between mb-4">
            <div>
              <h3 class="text-sm font-bold text-slate-800">% Asistencia por Carrera</h3>
              <p class="text-xs text-slate-500">Promedio de puntualidad y asistencia</p>
            </div>
            <button onclick="renderizarGraficas()" class="p-1.5 hover:bg-slate-100 rounded-lg text-slate-500 text-xs font-semibold">Actualizar</button>
          </div>
          <div class="relative h-60 w-full">
            <canvas id="chartAsistenciaCarreras"></canvas>
          </div>
        </div>

        <!-- Doughnut Chart: Sexo Breakdown -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs flex flex-col justify-between">
          <div>
            <h3 class="text-sm font-bold text-slate-800 mb-1">Distribución por Sexo (Demografía)</h3>
            <p class="text-xs text-slate-500 mb-4">Proporción de estudiantes Hombres y Mujeres</p>
          </div>
          <div class="relative h-52 w-full flex items-center justify-center">
            <canvas id="chartSexoDistribucion"></canvas>
          </div>
        </div>

        <!-- Bar Chart: Asistencia por Sexo -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs">
          <div>
            <h3 class="text-sm font-bold text-slate-800 mb-1">Comparativa de Asistencia por Sexo</h3>
            <p class="text-xs text-slate-500 mb-4">% Cumplimiento de asistencia de Hombres vs Mujeres</p>
          </div>
          <div class="relative h-52 w-full">
            <canvas id="chartAsistenciaSexo"></canvas>
          </div>
        </div>

      </div>

      <!-- Low Attendance Risk Students Table -->
      <div class="bg-white rounded-2xl border border-slate-200 shadow-xs overflow-hidden">
        <div class="px-5 py-4 bg-amber-50/50 border-b border-amber-200/60 flex items-center justify-between">
          <div class="flex items-center space-x-2">
            <span class="text-amber-600 text-lg">🚨</span>
            <div>
              <h3 class="text-sm font-bold text-amber-900">Alumnos Universitarios en Riesgo por Ausentismo</h3>
              <p class="text-xs text-amber-700">Estudiantes con porcentaje de asistencia menor al 80% en el semestre actual.</p>
            </div>
          </div>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-xs">
            <thead>
              <tr class="bg-slate-100 border-b border-slate-200 text-slate-500 uppercase text-3xs font-bold">
                <th class="p-3.5">Matrícula</th>
                <th class="p-3.5">Nombre Alumno</th>
                <th class="p-3.5">CURP</th>
                <th class="p-3.5 text-center">Sexo</th>
                <th class="p-3.5">Carrera / Grupo</th>
                <th class="p-3.5 text-center">Faltas</th>
                <th class="p-3.5 text-center">% Asistencia</th>
                <th class="p-3.5 text-right">Estatus</th>
              </tr>
            </thead>
            <tbody id="tbodyAlumnosRiesgo" class="divide-y divide-slate-100">
              <!-- JS Populated -->
            </tbody>
          </table>
        </div>
      </div>

    </section>

    <!-- SECTION 3: ALUMNOS Y CAMBIOS DE GRUPO -->
    <section id="tabAlumnos" class="tab-content hidden animate-fade-in space-y-6">
      
      <!-- Top Action Controls -->
      <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs flex flex-col md:flex-row gap-4 justify-between items-center">
        
        <div class="w-full md:w-auto flex flex-col sm:flex-row gap-3 w-full md:w-3/4">
          <!-- Search box -->
          <div class="relative w-full">
            <input type="text" id="inputBuscarAlumno" oninput="filtrarDirectorioAlumnos()" placeholder="Buscar por nombre, matrícula, CURP..." class="w-full pl-9 pr-4 py-2.5 bg-slate-50 border border-slate-300 rounded-xl text-xs font-semibold focus:ring-brand-500 focus:border-brand-500">
            <span class="absolute left-3 top-3 text-slate-400 text-xs">🔍</span>
          </div>

          <!-- Carrera Filter -->
          <select id="selectFiltroCarreraDirectorio" onchange="filtrarDirectorioAlumnos()" class="bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold">
            <option value="TODAS">Todas las Carreras</option>
            <option value="LOG">Lic. en Logística</option>
            <option value="DS">Ing. en Desarrollo Sustentable</option>
            <option value="SI">Ing. en Seguridad Informática</option>
          </select>

          <!-- Sexo Filter -->
          <select id="selectFiltroSexoDirectorio" onchange="filtrarDirectorioAlumnos()" class="bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold">
            <option value="TODOS">Todos los Sexos</option>
            <option value="H">Hombre (H)</option>
            <option value="M">Mujer (M)</option>
          </select>
        </div>

        <button onclick="abrirModalNuevoAlumno()" class="w-full md:w-auto px-4 py-2.5 bg-brand-600 hover:bg-brand-700 text-white font-bold text-xs rounded-xl shadow-xs transition flex items-center justify-center space-x-2 whitespace-nowrap">
          <span>➕</span>
          <span>Nuevo Alumno</span>
        </button>

      </div>

      <!-- Student Directory Table -->
      <div class="bg-white rounded-2xl border border-slate-200 shadow-xs overflow-hidden">
        <div class="px-5 py-4 bg-slate-50 border-b border-slate-200 flex items-center justify-between">
          <h2 class="text-sm font-bold text-slate-800">Directorio General de Estudiantes</h2>
          <span id="totalDirectorioCount" class="text-xs font-bold text-slate-500 bg-slate-200 px-2.5 py-1 rounded-full">0 Alumnos</span>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-xs">
            <thead>
              <tr class="bg-slate-100 border-b border-slate-200 text-slate-500 uppercase text-3xs font-bold tracking-wider">
                <th class="p-4">Matrícula</th>
                <th class="p-4">Apellido Paterno</th>
                <th class="p-4">Apellido Materno</th>
                <th class="p-4">Nombre(s)</th>
                <th class="p-4">CURP</th>
                <th class="p-4 text-center">Sexo</th>
                <th class="p-4">Grupo / Carrera</th>
                <th class="p-4 text-center">Acciones</th>
              </tr>
            </thead>
            <tbody id="tbodyDirectorioAlumnos" class="divide-y divide-slate-100">
              <!-- JS Populated -->
            </tbody>
          </table>
        </div>
      </div>

    </section>

    <!-- SECTION 4: IMPORTAR EXCEL / GOOGLE SHEETS / CSV -->
    <section id="tabImportar" class="tab-content hidden animate-fade-in space-y-6">
      
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-xs space-y-6">
        <div>
          <h2 class="text-base font-bold text-slate-900">Importación Masiva desde Excel / Sheets / CSV</h2>
          <p class="text-xs text-slate-500 mt-1">Estructura oficial requerida: <span class="font-bold text-slate-800">MATRICULA, APELLIDO PATERNO, APELLIDO MATERNO, NOMBRE, CURP, SEXO, GRUPO</span></p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">

          <!-- Option A: Upload Excel (.xlsx / .xls) / CSV File -->
          <div class="bg-slate-50 p-5 rounded-2xl border border-slate-200 flex flex-col justify-between">
            <div>
              <h3 class="text-sm font-bold text-slate-800 flex items-center space-x-2 mb-2">
                <span>📊</span>
                <span>Opción A: Archivo de Microsoft Excel (.xlsx / .csv)</span>
              </h3>
              
              <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2 mb-4">
                <p class="text-xs text-slate-500">
                  Descarga la plantilla oficial con los 8 campos estructurados:
                </p>
                <div class="flex items-center space-x-1.5 shrink-0 self-start sm:self-auto">
                  <button onclick="descargarPlantillaExcel()" class="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white border border-emerald-700 text-xs font-bold rounded-xl transition flex items-center space-x-1.5 shadow-2xs">
                    <span>📊</span>
                    <span>Descargar Plantilla Excel (.xlsx)</span>
                  </button>
                  <button onclick="descargarPlantillaCSV()" title="Descargar alternativamente en formato CSV" class="px-2.5 py-1.5 bg-slate-200 hover:bg-slate-300 text-slate-700 text-xs font-bold rounded-xl transition">
                    .CSV
                  </button>
                </div>
              </div>
              
              <div class="border-2 border-dashed border-emerald-300 rounded-2xl p-6 text-center hover:border-emerald-600 bg-white transition cursor-pointer" onclick="document.getElementById('inputFileExcel').click()">
                <p class="text-xs font-bold text-slate-700">Haz clic para seleccionar tu archivo Excel (.xlsx, .xls, .csv)</p>
                <p class="text-3xs text-slate-400 mt-1">Valida automáticamente MATRICULA, APELLIDOS, NOMBRE, CURP, SEXO (H/M)</p>
                <input type="file" id="inputFileExcel" accept=".xlsx, .xls, .csv" class="hidden" onchange="procesarArchivoExcel(this)">
              </div>
              <p id="nombreArchivoCargado" class="text-xs font-semibold text-emerald-700 mt-2 text-center"></p>
            </div>

            <div class="bg-amber-50 p-3 rounded-xl border border-amber-200 mt-4">
              <p class="text-3xs text-amber-800 font-semibold">💡 Nota: En la columna "SEXO" coloca <strong>H</strong> para Hombre o <strong>M</strong> para Mujer.</p>
            </div>
          </div>
          
          <!-- Option B: Paste from Excel / Google Sheets -->
          <div class="bg-slate-50 p-5 rounded-2xl border border-slate-200 flex flex-col justify-between">
            <div>
              <h3 class="text-sm font-bold text-slate-800 flex items-center space-x-2 mb-2">
                <span>📋</span>
                <span>Opción B: Copiar y Pegar celdas de Excel / Sheets</span>
              </h3>
              <p class="text-xs text-slate-500 mb-3">
              Copia las filas directamente desde Excel (Columnas: MATRICULA, A. PATERNO, A. MATERNO, NOMBRE, CURP, SEXO, GRUPO):
              </p>
              <textarea id="txtPegarSheets" rows="8" placeholder="2026LOG01	López	García	Matías Alexander	LOPM030415HDFR01	H	1° Semestre - Lic. en Logística
2026DS01	Gómez	Hernández	Sofía Mariana	GOHS040812MDFR02	M	1° Semestre - Ing. en Desarrollo Sustentable..." class="w-full bg-white border border-slate-300 rounded-xl p-3 text-xs font-mono focus:ring-brand-500"></textarea>
            </div>
            <button onclick="procesarTextoPegado()" class="mt-4 w-full py-2.5 bg-brand-600 hover:bg-brand-700 text-white font-bold text-xs rounded-xl shadow-xs transition flex items-center justify-center space-x-2">
              <span>🚀</span>
              <span>Procesar Celdas Pegadas</span>
            </button>
          </div>

        </div>

        <!-- Preview Processed Data -->
        <div id="seccionVistaPreviaImportacion" class="hidden space-y-4 pt-4 border-t border-slate-200">
          <div class="flex items-center justify-between">
            <h3 class="text-sm font-bold text-slate-800">Vista Previa de Alumnos Detectados</h3>
            <button onclick="confirmarImportacionFinal()" class="px-5 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs rounded-xl shadow-xs transition">
              ✅ Confirmar e Importar Alumnos a CONTROL ESCOLAR D.E.S
            </button>
          </div>
          <div class="max-h-60 overflow-y-auto rounded-xl border border-slate-200">
            <table class="w-full text-left border-collapse text-xs">
              <thead>
                <tr class="bg-slate-100 border-b border-slate-200 text-slate-500 uppercase text-3xs font-bold">
                                  <th class="p-3">Matrícula</th>
                                  <th class="p-3">Apellido Paterno</th>
                                  <th class="p-3">Apellido Materno</th>
                                  <th class="p-3">Nombre</th>
                                  <th class="p-3">CURP</th>
                                  <th class="p-3 text-center">Sexo</th>
                                  <th class="p-3">Grupo</th>
                                </tr>
              </thead>
              <tbody id="tbodyVistaPreviaImportar" class="divide-y divide-slate-100 font-mono text-2xs">
                <!-- JS Populated -->
              </tbody>
            </table>
          </div>
        </div>

      </div>

    </section>

    <!-- SECTION 5: HISTORIAL DE CAMBIOS -->
    <section id="tabHistorial" class="tab-content hidden animate-fade-in space-y-6">
      <div class="bg-white rounded-2xl border border-slate-200 shadow-xs overflow-hidden">
        <div class="px-5 py-4 bg-slate-50 border-b border-slate-200 flex items-center justify-between">
          <div>
            <h2 class="text-sm font-bold text-slate-800">Historial de Movimientos y Cambios de Grupo</h2>
            <p class="text-xs text-slate-500">Registro de auditoría en línea de transferencias de alumnos entre grupos universitarios.</p>
          </div>
          <span class="text-xs font-bold text-slate-600 bg-slate-200 px-3 py-1 rounded-full">Traza En Línea</span>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-xs">
            <thead>
              <tr class="bg-slate-100 border-b border-slate-200 text-slate-500 uppercase text-3xs font-bold tracking-wider">
                <th class="p-4">Fecha y Hora</th>
                <th class="p-4">Alumno(a) Transferido</th>
                <th class="p-4">Grupo Origen</th>
                <th class="p-4">Grupo Destino</th>
                <th class="p-4">Motivo del Cambio</th>
              </tr>
            </thead>
            <tbody id="tbodyHistorialCambios" class="divide-y divide-slate-100">
              <!-- JS Populated -->
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- SECTION 6: ALUMNOS DADOS DE BAJA -->
    <section id="tabBajas" class="tab-content hidden animate-fade-in space-y-6">
      <div class="bg-white rounded-2xl border border-slate-200 shadow-xs overflow-hidden">
        <div class="px-5 py-4 bg-rose-50/50 border-b border-rose-200/60 flex items-center justify-between">
          <div class="flex items-center space-x-2">
            <span class="text-rose-600 text-lg">🚫</span>
            <div>
              <h2 class="text-sm font-bold text-rose-900">Registro de Alumnos Dados de Baja</h2>
              <p class="text-xs text-rose-700">Listado oficial de estudiantes con baja registrada, mostrando día exacto y motivo.</p>
            </div>
          </div>
          <span id="totalBajasCount" class="text-xs font-bold text-rose-800 bg-rose-100 px-3 py-1 rounded-full border border-rose-200">0 Bajas</span>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-xs">
            <thead>
              <tr class="bg-slate-100 border-b border-slate-200 text-slate-500 uppercase text-3xs font-bold tracking-wider">
                <th class="p-4">Matrícula</th>
                <th class="p-4">Nombre Completo</th>
                <th class="p-4">CURP / Sexo</th>
                <th class="p-4">Último Grupo</th>
                <th class="p-4 text-center">Día de la Baja</th>
                <th class="p-4">Motivo / Causa</th>
                <th class="p-4 text-center">Acciones</th>
              </tr>
            </thead>
            <tbody id="tbodyBajas" class="divide-y divide-slate-100">
              <!-- JS Populated -->
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- SECTION 7: EXPEDIENTE / KARDEX DE ALUMNO -->
    <section id="tabKardex" class="tab-content hidden animate-fade-in space-y-6">
      
      <!-- Search & Selector Header -->
      <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs flex flex-col md:flex-row items-center justify-between gap-4">
        <div class="w-full md:w-2/3 flex flex-col sm:flex-row items-center gap-3">
          <div class="relative w-full">
            <input type="text" id="inputBuscarMatriculaKardex" placeholder="Ingresa matrícula, CURP o nombre del alumno..." class="w-full pl-9 pr-4 py-2.5 bg-slate-50 border border-slate-300 rounded-xl text-xs font-semibold focus:ring-brand-500 focus:border-brand-500" onkeyup="if(event.key==='Enter') buscarExpedientePorInput()">
            <span class="absolute left-3 top-3 text-slate-400 text-xs">🔍</span>
          </div>
          <button onclick="buscarExpedientePorInput()" class="w-full sm:w-auto px-5 py-2.5 bg-brand-600 hover:bg-brand-700 text-white font-bold text-xs rounded-xl shadow-xs transition flex items-center justify-center space-x-2 whitespace-nowrap">
            <span>🔎</span>
            <span>Buscar Expediente</span>
          </button>
        </div>

        <div class="w-full md:w-1/3 flex items-center justify-end space-x-2">
          <label class="text-xs font-semibold text-slate-500 whitespace-nowrap">Selección rápida:</label>
          <select id="selectRapidoAlumnoKardex" onchange="cargarExpedienteAlumno(this.value)" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold focus:ring-brand-500">
            <option value="">-- Seleccionar Alumno --</option>
          </select>
        </div>
      </div>

      <!-- Empty / Initial State -->
      <div id="kardexEstadoVacio" class="bg-white p-12 rounded-2xl border border-slate-200 text-center space-y-3 shadow-xs">
        <div class="w-16 h-16 bg-brand-50 text-brand-600 rounded-full flex items-center justify-center mx-auto text-3xl">👤</div>
        <h3 class="text-base font-bold text-slate-800">Consulta el Expediente del Alumno</h3>
        <p class="text-xs text-slate-500 max-w-md mx-auto">Ingresa la matrícula, CURP o nombre del estudiante arriba para consultar sus datos personales, género, grupo y desglose de asistencias.</p>
      </div>

      <!-- Student Profile & History Content (Hidden until searched) -->
      <div id="kardexContenidoAlumno" class="hidden space-y-6">
        
        <!-- Profile & Metrics Card -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-xs overflow-hidden">
          <div class="p-6 bg-gradient-to-r from-slate-900 to-brand-900 text-white flex flex-col md:flex-row items-center md:items-start justify-between gap-6">
            
            <!-- Photo & Basic Information -->
            <div class="flex flex-col sm:flex-row items-center sm:items-start space-y-4 sm:space-y-0 sm:space-x-5 text-center sm:text-left w-full md:w-auto">
              
              <!-- Student Photo Frame with Option to Change -->
              <div class="relative group">
                <div class="w-28 h-32 rounded-2xl overflow-hidden border-2 border-white/20 shadow-lg bg-slate-800 flex items-center justify-center">
                  <img id="kardexFotoImg" src="" alt="Foto Alumno" class="w-full h-full object-cover hidden" onerror="this.classList.add('hidden'); document.getElementById('kardexFotoFallback').classList.remove('hidden');">
                  <div id="kardexFotoFallback" class="flex flex-col items-center justify-center text-slate-400 p-2 text-center">
                    <span class="text-3xl mb-1">📷</span>
                    <span class="text-3xs">Sin Foto</span>
                  </div>
                </div>
                <!-- Change Photo Overlay Button -->
                <button onclick="promptCambiarFoto()" class="absolute bottom-1 right-1 bg-brand-600 hover:bg-brand-500 text-white p-1.5 rounded-xl shadow-md text-3xs font-bold transition flex items-center space-x-1" title="Cambiar foto de alumno">
                  <span>✏️</span>
                </button>
              </div>

              <!-- Student Details -->
              <div class="space-y-1">
                <div class="flex items-center space-x-2 flex-wrap gap-1">
                  <span id="kardexEstatusBadge" class="px-2.5 py-0.5 rounded-full text-3xs font-extrabold uppercase tracking-wider bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">ACTIVO</span>
                  <span id="kardexMatriculaBadge" class="font-mono text-xs font-bold text-brand-200 bg-white/10 px-2 py-0.5 rounded-md">MATRICULA</span>
                  <span id="kardexSexoBadge" class="font-mono text-xs font-bold text-purple-200 bg-purple-500/20 px-2 py-0.5 rounded-md border border-purple-400/30">SEXO: M</span>
                </div>
                <h2 id="kardexNombreAlumno" class="text-xl font-extrabold text-white">Nombre Completo</h2>
                <p id="kardexCurp" class="text-xs text-brand-200 font-mono">CURP: -</p>
                <p id="kardexCarreraGrupo" class="text-xs text-slate-300 font-medium">Carrera / Grupo</p>
                
                <div class="pt-2">
                  <button onclick="promptCambiarFoto()" class="text-3xs font-semibold text-brand-300 hover:text-white underline">
                    📷 Cargar / Modificar URL de Foto
                  </button>
                </div>
              </div>

            </div>

            <!-- Kardex Summary Stats -->
            <div class="grid grid-cols-2 sm:grid-cols-4 md:grid-cols-2 lg:grid-cols-4 gap-3 w-full md:w-auto">
              
              <div class="bg-white/10 backdrop-blur-md p-3.5 rounded-xl border border-white/10 text-center min-w-[100px]">
                <p class="text-3xs font-semibold text-slate-300 uppercase">% Asistencia</p>
                <p id="kardexPctAsistencia" class="text-xl font-extrabold text-emerald-400 mt-1">0%</p>
              </div>

              <div class="bg-white/10 backdrop-blur-md p-3.5 rounded-xl border border-white/10 text-center min-w-[100px]">
                <p class="text-3xs font-semibold text-slate-300 uppercase">Presentes</p>
                <p id="kardexTotalPresentes" class="text-xl font-extrabold text-white mt-1">0</p>
              </div>

              <div class="bg-white/10 backdrop-blur-md p-3.5 rounded-xl border border-white/10 text-center min-w-[100px]">
                <p class="text-3xs font-semibold text-slate-300 uppercase">Faltas</p>
                <p id="kardexTotalFaltas" class="text-xl font-extrabold text-rose-400 mt-1">0</p>
              </div>

              <div class="bg-white/10 backdrop-blur-md p-3.5 rounded-xl border border-white/10 text-center min-w-[100px]">
                <p class="text-3xs font-semibold text-slate-300 uppercase">Ret/Just</p>
                <p id="kardexTotalOtros" class="text-xl font-extrabold text-amber-300 mt-1">0</p>
              </div>

            </div>

          </div>
        </div>

        <!-- Attendance Logs Table -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-xs overflow-hidden">
          <div class="px-5 py-4 bg-slate-50 border-b border-slate-200 flex flex-col sm:flex-row items-center justify-between gap-3">
            <div>
              <h3 class="text-sm font-bold text-slate-800">Historial Detallado de Registros de Asistencia</h3>
              <p class="text-xs text-slate-500">Bitácora de asistencias, inasistencias y justificaciones ordenadas por fecha.</p>
            </div>
            <div class="flex items-center space-x-2">
              <span id="kardexTotalClasesBadge" class="bg-slate-200 text-slate-700 text-xs font-bold px-3 py-1 rounded-full">0 Registros</span>
            </div>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
              <thead>
                <tr class="bg-slate-100 border-b border-slate-200 text-slate-500 uppercase text-3xs font-bold tracking-wider">
                  <th class="p-4">Fecha</th>
                  <th class="p-4">Grupo Registrado</th>
                  <th class="p-4 text-center">Estado de Asistencia</th>
                  <th class="p-4">Observaciones / Justificante</th>
                </tr>
              </thead>
              <tbody id="tbodyKardexHistorial" class="divide-y divide-slate-100">
                <!-- JS Populated -->
              </tbody>
            </table>
          </div>
        </div>

      </div>

    </section>

  </main>

  <!-- MODAL: CAMBIO DE GRUPO EN LÍNEA -->
  <div id="modalCambioGrupo" class="hidden fixed inset-0 bg-slate-900/60 backdrop-blur-xs z-50 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-md w-full p-6 shadow-2xl border border-slate-100 space-y-5 animate-fade-in">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <h3 class="text-sm font-bold text-slate-900">Transferir Alumno de Grupo en Línea</h3>
        <button onclick="cerrarModalCambioGrupo()" class="text-slate-400 hover:text-slate-600 text-lg">✕</button>
      </div>

      <input type="hidden" id="modalIdAlumnoCambio">

      <div>
        <p class="text-xs text-slate-500">Alumno seleccionado:</p>
        <p id="modalNombreAlumnoCambio" class="text-sm font-extrabold text-slate-800 mt-0.5"></p>
        <p id="modalGrupoOrigenCambio" class="text-xs font-semibold text-brand-600 mt-1"></p>
      </div>

      <div>
        <label class="block text-xs font-bold text-slate-700 mb-1">Seleccionar Nuevo Grupo Destino:</label>
        <select id="selectNuevoGrupoModal" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold focus:ring-brand-500">
          <!-- JS Populated -->
        </select>
      </div>

      <div>
        <label class="block text-xs font-bold text-slate-700 mb-1">Motivo del Cambio o Reasignación:</label>
        <textarea id="txtMotivoCambioModal" rows="3" placeholder="Ej. Cambio de horario laboral, reajuste de cupo, solicitud del estudiante..." class="w-full bg-slate-50 border border-slate-300 rounded-xl p-2.5 text-xs focus:ring-brand-500"></textarea>
      </div>

      <div class="flex items-center space-x-3 pt-2">
        <button onclick="cerrarModalCambioGrupo()" class="w-1/2 py-2.5 border border-slate-300 text-slate-600 hover:bg-slate-50 font-bold text-xs rounded-xl transition">
          Cancelar
        </button>
        <button onclick="confirmarCambioGrupo()" class="w-1/2 py-2.5 bg-brand-600 hover:bg-brand-700 text-white font-bold text-xs rounded-xl shadow-xs transition">
          Confirmar Cambio
        </button>
      </div>
    </div>
  </div>

  <!-- MODAL: NUEVO ALUMNO -->
  <div id="modalNuevoAlumno" class="hidden fixed inset-0 bg-slate-900/60 backdrop-blur-xs z-50 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-md w-full p-6 shadow-2xl border border-slate-100 space-y-4 animate-fade-in max-h-[90vh] overflow-y-auto">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <h3 class="text-sm font-bold text-slate-900">Registrar Alumno Universitario</h3>
        <button onclick="cerrarModalNuevoAlumno()" class="text-slate-400 hover:text-slate-600 text-lg">✕</button>
      </div>

      <div class="space-y-3">
        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">Matrícula:</label>
          <input type="text" id="nuevoMatricula" placeholder="Ej. 2026LOG05" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold">
        </div>
        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">Apellido Paterno:</label>
          <input type="text" id="nuevoApellidoPaterno" placeholder="Ej. Hernández" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold">
        </div>
        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">Apellido Materno:</label>
          <input type="text" id="nuevoApellidoMaterno" placeholder="Ej. Gómez" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold">
        </div>
        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">Nombre(s):</label>
          <input type="text" id="nuevoNombre" placeholder="Ej. Ana Valeria" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold">
        </div>
        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">CURP:</label>
          <input type="text" id="nuevoCurp" placeholder="Ej. HEGA040315MDFR01" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold uppercase font-mono">
        </div>
        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">Sexo:</label>
          <select id="nuevoSexo" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold">
            <option value="H">Hombre (H)</option>
            <option value="M">Mujer (M)</option>
          </select>
        </div>
        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">Asignar a Grupo:</label>
          <select id="nuevoIdGrupo" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs rounded-xl p-2.5 font-semibold">
            <!-- JS Populated -->
          </select>
        </div>
      </div>

      <div class="flex items-center space-x-3 pt-3">
        <button onclick="cerrarModalNuevoAlumno()" class="w-1/2 py-2.5 border border-slate-300 text-slate-600 font-bold text-xs rounded-xl">
          Cancelar
        </button>
        <button onclick="guardarNuevoAlumno()" class="w-1/2 py-2.5 bg-brand-600 hover:bg-brand-700 text-white font-bold text-xs rounded-xl shadow-xs">
          Guardar Alumno
        </button>
      </div>
    </div>
  </div>

  <!-- MODAL: DAR DE BAJA ALUMNO -->
  <div id="modalBajaAlumno" class="hidden fixed inset-0 bg-slate-900/60 backdrop-blur-xs z-50 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-md w-full p-6 shadow-2xl border border-slate-100 space-y-5 animate-fade-in">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <h3 class="text-sm font-bold text-rose-900 flex items-center space-x-2">
          <span>🚫</span>
          <span>Registrar Baja de Alumno</span>
        </h3>
        <button onclick="cerrarModalBajaAlumno()" class="text-slate-400 hover:text-slate-600 text-lg">✕</button>
      </div>

      <input type="hidden" id="modalIdAlumnoBaja">

      <div>
        <p class="text-xs text-slate-500">Alumno a procesar:</p>
        <p id="modalNombreAlumnoBaja" class="text-sm font-extrabold text-slate-800 mt-0.5"></p>
        <p id="modalMatriculaAlumnoBaja" class="text-xs font-semibold text-rose-600 mt-1"></p>
      </div>

      <div>
        <label class="block text-xs font-bold text-slate-700 mb-1">Fecha de la Baja:</label>
        <input type="date" id="inputFechaBajaModal" class="w-full bg-slate-50 border border-slate-300 text-slate-800 text-xs font-semibold rounded-xl p-2.5 focus:ring-brand-500">
      </div>

      <div>
        <label class="block text-xs font-bold text-slate-700 mb-1">Motivo o Causa de la Baja:</label>
        <textarea id="txtMotivoBajaModal" rows="3" placeholder="Ej. Cambio de institución, retiro voluntario, reprobación..." class="w-full bg-slate-50 border border-slate-300 rounded-xl p-2.5 text-xs focus:ring-brand-500"></textarea>
      </div>

      <div class="flex items-center space-x-3 pt-2">
        <button onclick="cerrarModalBajaAlumno()" class="w-1/2 py-2.5 border border-slate-300 text-slate-600 hover:bg-slate-50 font-bold text-xs rounded-xl transition">
          Cancelar
        </button>
        <button onclick="confirmarBajaAlumno()" class="w-1/2 py-2.5 bg-rose-600 hover:bg-rose-700 text-white font-bold text-xs rounded-xl shadow-xs transition">
          Confirmar Baja
        </button>
      </div>
    </div>
  </div>

  <!-- Footer -->
  <footer class="bg-white border-t border-slate-200 py-4 mt-8">
    <div class="max-w-7xl mx-auto px-4 text-center">
      <p class="text-3xs text-slate-400 font-medium">Control Escolar Universitario © 2026 — Programas de Lic. en Logística, Ing. en Desarrollo Sustentable e Ing. en Seguridad Informática</p>
    </div>
  </footer>

  <!-- Application Core Script -->
  <script>
    // System State
    const APP_STATE = {
      fechaSeleccionada: new Date().toISOString().split('T')[0],
      grupos: [
        { id: "GRP-LOG-1", nombre: "1° Semestre - Lic. en Logística", carrera: "LOG" },
        { id: "GRP-LOG-3", nombre: "3° Semestre - Lic. en Logística", carrera: "LOG" },
        { id: "GRP-DS-1", nombre: "1° Semestre - Ing. en Desarrollo Sustentable", carrera: "DS" },
        { id: "GRP-DS-3", nombre: "3° Semestre - Ing. en Desarrollo Sustentable", carrera: "DS" },
        { id: "GRP-SI-1", nombre: "1° Semestre - Ing. en Seguridad Informática", carrera: "SI" },
        { id: "GRP-SI-3", nombre: "3° Semestre - Ing. en Seguridad Informática", carrera: "SI" }
      ],
      alumnos: [
        { id: "ALU-01", matricula: "2026LOG01", apellidoPaterno: "López", apellidoMaterno: "García", nombre: "Matías Alexander", curp: "LOPM030415HDFR01", sexo: "H", idGrupo: "GRP-LOG-1" },
        { id: "ALU-02", matricula: "2026LOG02", apellidoPaterno: "Morales", apellidoMaterno: "Sánchez", nombre: "Sofía Mariana", curp: "MORS040812MDFR02", sexo: "M", idGrupo: "GRP-LOG-1" },
        { id: "ALU-03", matricula: "2026DS01", apellidoPaterno: "Gómez", apellidoMaterno: "Hernández", nombre: "Diego Fernando", curp: "GOHD031120HDFR03", sexo: "H", idGrupo: "GRP-DS-1" },
        { id: "ALU-04", matricula: "2026DS02", apellidoPaterno: "Ramírez", apellidoMaterno: "Torres", nombre: "Camila Andrea", curp: "RATC040210MDFR04", sexo: "M", idGrupo: "GRP-DS-3" },
        { id: "ALU-05", matricula: "2026SI01", apellidoPaterno: "Torres", apellidoMaterno: "Vásquez", nombre: "Lucas Emmanuel", curp: "TOVL030905HDFR05", sexo: "H", idGrupo: "GRP-SI-1" },
        { id: "ALU-06", matricula: "2026SI02", apellidoPaterno: "Castro", apellidoMaterno: "Mendoza", nombre: "Valentina Isabel", curp: "CAMV040618MDFR06", sexo: "M", idGrupo: "GRP-SI-1" }
      ], 
      bajas: [],   
      asistencias: [],
      historialCambios: []
    };

    // Persistence helpers: save/load subset of APP_STATE to localStorage
    function saveAppState() {
      try {
        const snapshot = {
          fechaSeleccionada: APP_STATE.fechaSeleccionada,
          grupos: APP_STATE.grupos,
          alumnos: APP_STATE.alumnos,
          bajas: APP_STATE.bajas,
          asistencias: APP_STATE.asistencias,
          historialCambios: APP_STATE.historialCambios
        };
        localStorage.setItem('EDU_APP_STATE_v1', JSON.stringify(snapshot));
      } catch (e) {
        console.error('saveAppState error', e);
      }
    }

    function loadAppState() {
      try {
        const raw = localStorage.getItem('EDU_APP_STATE_v1');
        if (raw) {
          const parsed = JSON.parse(raw);
          if (parsed.fechaSeleccionada) APP_STATE.fechaSeleccionada = parsed.fechaSeleccionada;
          if (Array.isArray(parsed.grupos)) APP_STATE.grupos = parsed.grupos;
          if (Array.isArray(parsed.alumnos)) APP_STATE.alumnos = parsed.alumnos;
          if (Array.isArray(parsed.bajas)) APP_STATE.bajas = parsed.bajas;
          if (Array.isArray(parsed.asistencias)) APP_STATE.asistencias = parsed.asistencias;
          if (Array.isArray(parsed.historialCambios)) APP_STATE.historialCambios = parsed.historialCambios;
        }
      } catch (e) {
        console.error('loadAppState error', e);
      }
    }

    // Load persisted data (if any)
    loadAppState();

    let alumnosAImportar = [];
    let chartCarrerasInstance = null;
    let chartSexoDistribucionInstance = null;
    let chartAsistenciaSexoInstance = null;

    // Helper: Build Full Name
    function obtenerNombreCompleto(alumno) {
      if(!alumno) return '';
      if(alumno.nombreCompleto) return alumno.nombreCompleto;
      const apPaterno = alumno.apellidoPaterno || '';
      const apMaterno = alumno.apellidoMaterno || '';
      const nombres = alumno.nombre || '';
      return `${apPaterno} ${apMaterno} ${nombres}`.replace(/\s+/g, ' ').trim();
    }

    // Helper: Normalize Sexo Badge
    function formatearSexoBadge(sexo) {
      const s = (sexo || 'H').toUpperCase().trim();
      if(s === 'H' || s === 'HOMBRE' || s === 'MASCULINO') {
        return `<span class="bg-blue-100 text-blue-800 text-3xs font-extrabold px-2 py-0.5 rounded-md border border-blue-200">H</span>`;
      } else {
        return `<span class="bg-purple-100 text-purple-800 text-3xs font-extrabold px-2 py-0.5 rounded-md border border-purple-200">M</span>`;
      }
    }

    // Initialization on window load
    window.onload = function() {
      document.getElementById('inputFechaGlobal').value = APP_STATE.fechaSeleccionada;
      filtrarGruposPaseLista();
      cargarDirectorioAlumnos();
      cargarHistorialCambios();
      cargarTablaBajas();
      pobladorSelectsGruposModales();
      poblarSelectRapidoKardex();
    };

    function pobladorSelectsGruposModales() {
      const selects = [document.getElementById('nuevoIdGrupo')];
      selects.forEach(select => {
        if(select) {
          select.innerHTML = '';
          APP_STATE.grupos.forEach(g => {
            const opt = document.createElement('option');
            opt.value = g.id;
            opt.textContent = `${g.nombre}`;
            select.appendChild(opt);
          });
        }
      });
    }

    // Update global date
    function actualizarFechaGlobal(nuevaFecha) {
      APP_STATE.fechaSeleccionada = nuevaFecha;
      cargarTablaPaseLista();
      mostrarToast(`Fecha de trabajo: ${nuevaFecha}`);
    }

    // Filter groups for attendance sheet
    function filtrarGruposPaseLista() {
      const carrera = document.getElementById('selectCarreraPase').value;
      const selectGrupo = document.getElementById('selectGrupoPase');
      selectGrupo.innerHTML = '';

      const gruposFiltrados = carrera === 'TODAS' 
        ? APP_STATE.grupos 
        : APP_STATE.grupos.filter(g => g.carrera === carrera);

      if (gruposFiltrados.length === 0) {
        const opt = document.createElement('option');
        opt.value = '';
        opt.textContent = 'Sin grupos disponibles';
        selectGrupo.appendChild(opt);
      } else {
        gruposFiltrados.forEach(g => {
          const opt = document.createElement('option');
          opt.value = g.id;
        opt.textContent = `${g.nombre}`;
          selectGrupo.appendChild(opt);
        });
      }

        // Add an option to allow creating a new custom group quickly
        const crearOpt = document.createElement('option');
        crearOpt.value = '__CREAR_NUEVO__';
        crearOpt.textContent = '+ Crear / Editar grupo...';
        selectGrupo.appendChild(crearOpt);

        cargarTablaPaseLista();
      }

      // Allow editing or creating a group from the Pase de Lista area
      function editarGrupoPase() {
        const selectGrupo = document.getElementById('selectGrupoPase');
        const carrera = document.getElementById('selectCarreraPase').value || 'TODAS';
        let currentValue = selectGrupo.value;
        let currentText = '';

        if (currentValue && currentValue !== '__CREAR_NUEVO__') {
          const g = APP_STATE.grupos.find(x => x.id === currentValue);
          currentText = g ? g.nombre : '';
        }

        const nuevoNombre = prompt('Editar nombre del Grupo / Semestre (ej: "1° Semestre - Lic. en Logística"):', currentText || '');
        if (nuevoNombre === null) return; // usuario canceló
        const nombreTrim = (nuevoNombre || '').trim();
        if (!nombreTrim) {
          mostrarToast('Nombre de grupo inválido.');
          return;
        }

        if (currentValue && currentValue !== '__CREAR_NUEVO__') {
          // Actualizar grupo existente
          const idx = APP_STATE.grupos.findIndex(x => x.id === currentValue);
          if (idx !== -1) {
            APP_STATE.grupos[idx].nombre = nombreTrim;
            mostrarToast('Nombre de grupo actualizado');
          try { saveAppState(); } catch(e) { console.error('persist after editar group', e); }
          }
        } else {
          // Crear nuevo grupo asignado a la carrera seleccionada
          const newId = `GRP-CUSTOM-${Date.now()}`;
          const newGrupo = { id: newId, nombre: nombreTrim, carrera: carrera === 'TODAS' ? 'GEN' : carrera };
          APP_STATE.grupos.push(newGrupo);
          mostrarToast('Nuevo grupo creado');
          try { saveAppState(); } catch(e) { console.error('persist after crear group', e); }
          currentValue = newId;
        }

        // Refiltrar y seleccionar el grupo editado/creado
        filtrarGruposPaseLista();
        // Small delay to ensure options are regenerated
        setTimeout(() => {
          const sel = document.getElementById('selectGrupoPase');
          if (sel) sel.value = currentValue;
          cargarTablaPaseLista();
        }, 50);
      }

    // Populate attendance table
    function cargarTablaPaseLista() {
      const idGrupo = document.getElementById('selectGrupoPase').value;
          if (idGrupo === '__CREAR_NUEVO__') { editarGrupoPase(); return; }
          const tbody = document.getElementById('tbodyPaseLista');
          tbody.innerHTML = '';

      const grupo = APP_STATE.grupos.find(g => g.id === idGrupo);
      const alumnosGrupo = APP_STATE.alumnos.filter(a => a.idGrupo === idGrupo);

      document.getElementById('badgeTotalAlumnosLista').innerText = `${alumnosGrupo.length} Alumnos`;

      if (!grupo) {
        document.getElementById('tituloPaseLista').innerText = 'Pase de Lista de Grupo';
        document.getElementById('subtituloPaseLista').innerText = 'Selecciona un grupo para comenzar.';
        tbody.innerHTML = `<tr><td colspan="6" class="p-8 text-center text-slate-400 font-medium">Selecciona un grupo válido para tomar asistencia.</td></tr>`;
        return;
      }

      document.getElementById('tituloPaseLista').innerText = `Pase de Lista: ${grupo.nombre}`;
      document.getElementById('subtituloPaseLista').innerText = `Fecha: ${APP_STATE.fechaSeleccionada}`;

      if (alumnosGrupo.length === 0) {
        tbody.innerHTML = `<tr><td colspan="6" class="p-8 text-center text-slate-400 font-medium">No hay alumnos asignados a este grupo actualmente.</td></tr>`;
        return;
      }

      alumnosGrupo.forEach(alumno => {
        const regPrevio = APP_STATE.asistencias.find(ast => ast.idAlumno === alumno.id && ast.fecha === APP_STATE.fechaSeleccionada) || { estado: 'presente', observacion: '' };
        const nombreComp = obtenerNombreCompleto(alumno);

        const tr = document.createElement('tr');
        tr.className = "hover:bg-slate-50 transition border-b border-slate-100";
        tr.innerHTML = `
          <td class="p-4 font-mono font-bold text-slate-700">${alumno.matricula}</td>
          <td class="p-4 font-bold text-slate-900">${nombreComp}</td>
          <td class="p-4">${formatearSexoBadge(alumno.sexo)}</td>
          <td class="p-4 text-slate-600">${grupo.nombre}</td>
          <td class="p-4 text-center">
            <select data-alumno-id="${alumno.id}" class="select-estado-asistencia bg-slate-50 border border-slate-300 font-bold text-xs rounded-lg p-2 focus:ring-brand-500">
              <option value="presente" ${regPrevio.estado === 'presente' ? 'selected' : ''}>Presente (P)</option>
              <option value="retardo" ${regPrevio.estado === 'retardo' ? 'selected' : ''}>Retardo (R)</option>
              <option value="falta" ${regPrevio.estado === 'falta' ? 'selected' : ''}>Falta (F)</option>
              <option value="justificado" ${regPrevio.estado === 'justificado' ? 'selected' : ''}>Justificado (J)</option>
            </select>
          </td>
          <td class="p-4">
            <input type="text" data-alumno-id="${alumno.id}" value="${regPrevio.observacion || ''}" placeholder="Observación o nota..." class="input-obs-asistencia w-full bg-slate-50 border border-slate-300 text-xs rounded-lg px-2.5 py-1.5 focus:ring-brand-500">
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    // Bulk select attendance
    function marcarTodos(estado) {
      const selects = document.querySelectorAll('.select-estado-asistencia');
      selects.forEach(sel => { sel.value = estado; });
      mostrarToast(`Todos marcados como ${estado.toUpperCase()}`);
    }

    // Save attendance list
    function guardarAsistencias() {
      const idGrupo = document.getElementById('selectGrupoPase').value;
      if (!idGrupo) {
        mostrarToast("Selecciona un grupo para guardar asistencias");
        return;
      }

      const selects = document.querySelectorAll('.select-estado-asistencia');
      if (selects.length === 0) {
        mostrarToast("No hay alumnos en el grupo actual");
        return;
      }

      selects.forEach(sel => {
        const idAlumno = sel.getAttribute('data-alumno-id');
        const estado = sel.value;
        const inputObs = document.querySelector(`.input-obs-asistencia[data-alumno-id="${idAlumno}"]`);
        const observacion = inputObs ? inputObs.value.trim() : '';

        APP_STATE.asistencias = APP_STATE.asistencias.filter(a => !(a.idAlumno === idAlumno && a.fecha === APP_STATE.fechaSeleccionada));

        APP_STATE.asistencias.push({
          id: `AST-${Date.now()}-${idAlumno}`,
          idAlumno,
          idGrupo,
          fecha: APP_STATE.fechaSeleccionada,
          estado,
          observacion
        });
      });

      mostrarToast("Asistencias guardadas correctamente");
      try { saveAppState(); } catch(e) { console.error('persist after guardarAsistencias', e); }
    }

    // Statistics & Chart computation
    function calcularYMostrarEstadisticas() {
      const totalRegistros = APP_STATE.asistencias.length;
      let presentes = 0, faltas = 0, retardos = 0, justificados = 0;

      APP_STATE.asistencias.forEach(a => {
        if (a.estado === 'presente') presentes++;
        else if (a.estado === 'falta') faltas++;
        else if (a.estado === 'retardo') retardos++;
        else if (a.estado === 'justificado') justificados++;
      });

      const promedio = totalRegistros > 0 ? (((presentes + retardos + justificados) / totalRegistros) * 100).toFixed(1) : "100.0";
      document.getElementById('kpiPromedioGlobal').innerText = `${promedio}%`;

      // Demographic KPIs by Sexo
      const totalAlumnos = APP_STATE.alumnos.length;
      document.getElementById('kpiTotalAlumnosActivos').innerText = totalAlumnos;

      let countHombres = 0, countMujeres = 0;
      APP_STATE.alumnos.forEach(a => {
        const s = (a.sexo || 'H').toUpperCase().trim();
        if(s === 'H' || s === 'HOMBRE' || s === 'MASCULINO') countHombres++;
        else countMujeres++;
      });

      document.getElementById('kpiTotalHombres').innerText = countHombres;
      document.getElementById('kpiTotalMujeres').innerText = countMujeres;

      const pctH = totalAlumnos > 0 ? ((countHombres / totalAlumnos) * 100).toFixed(1) : "0.0";
      const pctM = totalAlumnos > 0 ? ((countMujeres / totalAlumnos) * 100).toFixed(1) : "0.0";

      document.getElementById('kpiPctHombres').innerText = `${pctH}% del Total`;
      document.getElementById('kpiPctMujeres').innerText = `${pctM}% del Total`;

      // Risk students
      const alumnosRiesgo = [];
      APP_STATE.alumnos.forEach(alumno => {
        const regAlumno = APP_STATE.asistencias.filter(a => a.idAlumno === alumno.id);
        if (regAlumno.length > 0) {
          const p = regAlumno.filter(r => r.estado === 'presente' || r.estado === 'retardo' || r.estado === 'justificado').length;
          const f = regAlumno.filter(r => r.estado === 'falta').length;
          const pct = (p / regAlumno.length) * 100;
          if (pct < 80) {
            alumnosRiesgo.push({ alumno, pct: pct.toFixed(1), faltas: f });
          }
        }
      });

      document.getElementById('kpiAlumnosRiesgo').innerText = alumnosRiesgo.length;

      const tbodyRiesgo = document.getElementById('tbodyAlumnosRiesgo');
      tbodyRiesgo.innerHTML = '';

      if (alumnosRiesgo.length === 0) {
        tbodyRiesgo.innerHTML = `<tr><td colspan="8" class="p-6 text-center text-slate-400 font-medium">No hay alumnos en riesgo de ausentismo.</td></tr>`;
      } else {
        alumnosRiesgo.forEach(item => {
          const grupo = APP_STATE.grupos.find(g => g.id === item.alumno.idGrupo) || { nombre: 'N/A' };
          const nombreComp = obtenerNombreCompleto(item.alumno);

          const tr = document.createElement('tr');
          tr.className = "hover:bg-amber-50/50 border-b border-slate-100";
          tr.innerHTML = `
            <td class="p-3.5 font-mono font-bold text-slate-700">${item.alumno.matricula}</td>
            <td class="p-3.5 font-bold text-slate-900">${nombreComp}</td>
            <td class="p-3.5 font-mono text-slate-500">${item.alumno.curp || '-'}</td>
            <td class="p-3.5 text-center">${formatearSexoBadge(item.alumno.sexo)}</td>
            <td class="p-3.5 text-slate-600">${grupo.nombre}</td>
            <td class="p-3.5 text-center font-bold text-rose-600">${item.faltas}</td>
            <td class="p-3.5 text-center font-extrabold text-amber-700 font-mono">${item.pct}%</td>
            <td class="p-3.5 text-right"><span class="bg-amber-100 text-amber-800 text-3xs font-bold px-2 py-0.5 rounded-full">Riesgo</span></td>
          `;
          tbodyRiesgo.appendChild(tr);
        });
      }

      renderizarGraficas();
    }

    // Render Chart.js
    function renderizarGraficas() {
      if (typeof Chart === 'undefined') return;

      // Chart 1: Carreras
      const ctxCarreras = document.getElementById('chartAsistenciaCarreras');
      if (ctxCarreras) {
        if (chartCarrerasInstance) chartCarrerasInstance.destroy();

        const carreras = [
          { code: 'LOG', label: 'Lic. en Logística' },
          { code: 'DS', label: 'Ing. en Des. Sustentable' },
          { code: 'SI', label: 'Ing. en Seg. Informática' }
        ];

        const dataCarreras = carreras.map(c => {
          const gruposC = APP_STATE.grupos.filter(g => g.carrera === c.code).map(g => g.id);
          const reg = APP_STATE.asistencias.filter(a => gruposC.includes(a.idGrupo));
          if (reg.length === 0) return 100;
          const ok = reg.filter(a => a.estado !== 'falta').length;
          return ((ok / reg.length) * 100).toFixed(1);
        });

        chartCarrerasInstance = new Chart(ctxCarreras, {
          type: 'bar',
          data: {
            labels: carreras.map(c => c.label),
            datasets: [{
              label: '% Asistencia',
              data: dataCarreras,
              backgroundColor: ['#4f46e5', '#10b981', '#06b6d4'],
              borderRadius: 8
            }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: { y: { min: 0, max: 100 } },
            plugins: { legend: { display: false } }
          }
        });
      }

      // Chart 2: Sexo Demografía (Doughnut)
      const ctxSexoDist = document.getElementById('chartSexoDistribucion');
      if (ctxSexoDist) {
        if (chartSexoDistribucionInstance) chartSexoDistribucionInstance.destroy();

        let countH = 0, countM = 0;
        APP_STATE.alumnos.forEach(a => {
          const s = (a.sexo || 'H').toUpperCase().trim();
          if(s === 'H' || s === 'HOMBRE' || s === 'MASCULINO') countH++;
          else countM++;
        });

        chartSexoDistribucionInstance = new Chart(ctxSexoDist, {
          type: 'doughnut',
          data: {
            labels: ['Hombres (H)', 'Mujeres (M)'],
            datasets: [{
              data: [countH, countM],
              backgroundColor: ['#2563eb', '#9333ea']
            }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { position: 'bottom' } }
          }
        });
      }

      // Chart 3: Asistencia por Sexo (Bar)
      const ctxAsistenciaSexo = document.getElementById('chartAsistenciaSexo');
      if (ctxAsistenciaSexo) {
        if (chartAsistenciaSexoInstance) chartAsistenciaSexoInstance.destroy();

        const idsHombres = APP_STATE.alumnos.filter(a => {
          const s = (a.sexo || 'H').toUpperCase().trim();
          return s === 'H' || s === 'HOMBRE' || s === 'MASCULINO';
        }).map(a => a.id);

        const idsMujeres = APP_STATE.alumnos.filter(a => !idsHombres.includes(a.id)).map(a => a.id);

        const regH = APP_STATE.asistencias.filter(a => idsHombres.includes(a.idAlumno));
        const regM = APP_STATE.asistencias.filter(a => idsMujeres.includes(a.idAlumno));

        const pctH = regH.length > 0 ? ((regH.filter(x => x.estado !== 'falta').length / regH.length) * 100).toFixed(1) : 100;
        const pctM = regM.length > 0 ? ((regM.filter(x => x.estado !== 'falta').length / regM.length) * 100).toFixed(1) : 100;

        chartAsistenciaSexoInstance = new Chart(ctxAsistenciaSexo, {
          type: 'bar',
          data: {
            labels: ['Hombres (H)', 'Mujeres (M)'],
            datasets: [{
              label: '% Asistencia',
              data: [pctH, pctM],
              backgroundColor: ['#3b82f6', '#a855f7'],
              borderRadius: 8
            }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: { y: { min: 0, max: 100 } },
            plugins: { legend: { display: false } }
          }
        });
      }
    }

    // Notification Toast System
    function mostrarToast(mensaje, icono = "") {
      const toast = document.getElementById('toastNotification');
      document.getElementById('toastMessage').innerText = mensaje;
      // if icono provided, show it, otherwise clear icon text
      document.getElementById('toastIcon').innerText = icono || '';
      toast.classList.remove('hidden');
      setTimeout(() => { toast.classList.add('hidden'); }, 3000);
    }

    // Attendance by day: compute and render breakdown by group and gender
    function calcularAsistenciaPorDia(fecha) {
      fecha = fecha || APP_STATE.fechaSeleccionada;
      // Map: groupId -> { grupo: object, hombres: [], mujeres: [], total: 0 }
      const map = {};
      APP_STATE.grupos.forEach(g => {
        map[g.id] = { grupo: g, hombres: [], mujeres: [], otros: [], total: 0 };
      });

      // iterate over asistencias for the date
      APP_STATE.asistencias.filter(a => a.fecha === fecha).forEach(a => {
        const alumno = APP_STATE.alumnos.find(al => al.id === a.idAlumno) || APP_STATE.bajas.find(b => b.idAlumno === a.idAlumno);
        const gId = a.idGrupo;
        if (!map[gId]) {
          // group might not exist in APP_STATE.grupos (skip or create placeholder)
          map[gId] = { grupo: { id: gId, nombre: a.grupoNombre || 'Grupo desconocido', carrera: 'N/A' }, hombres: [], mujeres: [], otros: [], total: 0 };
        }
        const target = map[gId];
        const sexo = (alumno && alumno.sexo ? alumno.sexo : (a.sexo || 'H')).toString().toUpperCase().trim();
        const nombre = alumno ? obtenerNombreCompleto(alumno) : (a.nombre || 'Sin nombre');
        if (sexo === 'M' || sexo === 'MUJER' || sexo === 'FEMENINO') target.mujeres.push({ id: a.idAlumno, nombre, estado: a.estado });
        else if (sexo === 'H' || sexo === 'HOMBRE' || sexo === 'MASCULINO') target.hombres.push({ id: a.idAlumno, nombre, estado: a.estado });
        else target.otros.push({ id: a.idAlumno, nombre, estado: a.estado });
        target.total++;
      });

      return map;
    }

    function renderEstadisticasAsistenciaPorDia(fecha) {
      fecha = fecha || APP_STATE.fechaSeleccionada;
      const cont = document.getElementById('estadisticasAsistenciaPorDia');
      if (!cont) return;
      cont.innerHTML = '';

      const data = calcularAsistenciaPorDia(fecha);
      const keys = Object.keys(data).sort((a,b) => {
        const na = data[a].grupo.nombre || '';
        const nb = data[b].grupo.nombre || '';
        return na.localeCompare(nb, 'es');
      });

      if (keys.length === 0) {
        cont.innerHTML = `<div class="p-4 text-slate-500 text-xs">No hay datos de asistencia para ${fecha}.</div>`;
        return;
      }

      // Summary header
      const totalH = keys.reduce((s,k)=> s + data[k].hombres.length, 0);
      const totalM = keys.reduce((s,k)=> s + data[k].mujeres.length, 0);
      const totalO = keys.reduce((s,k)=> s + data[k].otros.length, 0);
      const resumen = document.createElement('div');
      resumen.className = 'flex items-center justify-between p-3 border rounded-lg bg-slate-50 mb-3';
      resumen.innerHTML = `<div class="text-sm font-bold">Resumen ${fecha}</div><div class="text-xs text-slate-600">Hombres: <span class="font-extrabold">${totalH}</span> — Mujeres: <span class="font-extrabold">${totalM}</span> — Otros: <span class="font-extrabold">${totalO}</span></div>`;
      cont.appendChild(resumen);

      // Per-group cards
      keys.forEach(k => {
        const item = data[k];
        const card = document.createElement('div');
        card.className = 'p-4 border rounded-lg bg-white shadow-sm';
        const g = item.grupo;
        const hCount = item.hombres.length;
        const mCount = item.mujeres.length;
        const oCount = item.otros.length;

        // Build simple table: two columns with lists
        let html = `
          <div class="flex items-start justify-between">
            <div>
              <div class="text-sm font-bold">${g.nombre}</div>
              <div class="text-3xs text-slate-500">Grupo ID: ${g.id}</div>
            </div>
            <div class="text-xs text-slate-600">Total asistentes: <span class="font-extrabold">${item.total}</span></div>
          </div>
          <div class="grid grid-cols-2 gap-4 mt-3">
            <div>
              <div class="text-3xs font-bold text-slate-700 mb-1">Hombres (${hCount})</div>
              <ul class="text-xs text-slate-600 list-disc pl-4 max-h-40 overflow-auto">`;

        item.hombres.forEach(h => { html += `<li title="${h.estado}">${h.nombre} <span class="text-3xs text-slate-400">(${h.estado})</span></li>`; });
        html += `</ul></div>`;

        html += `<div>
              <div class="text-3xs font-bold text-slate-700 mb-1">Mujeres (${mCount})</div>
              <ul class="text-xs text-slate-600 list-disc pl-4 max-h-40 overflow-auto">`;
        item.mujeres.forEach(m => { html += `<li title="${m.estado}">${m.nombre} <span class="text-3xs text-slate-400">(${m.estado})</span></li>`; });
        html += `</ul></div>`;

        if (oCount > 0) {
          html += `<div class="col-span-2 mt-3 text-3xs font-bold text-slate-700">Otros (${oCount})</div><div class="col-span-2"><ul class="text-xs text-slate-600 list-disc pl-4 max-h-40 overflow-auto">`;
          item.otros.forEach(o => { html += `<li title="${o.estado}">${o.nombre} <span class="text-3xs text-slate-400">(${o.estado})</span></li>`; });
          html += `</ul></div>`;
        }

        html += `</div>`; // close grid

        card.innerHTML = html;
        cont.appendChild(card);
      });

    }

    // Tab switching
    function cambiarTab(tabId) {
      document.querySelectorAll('.tab-content').forEach(el => el.classList.add('hidden'));
      document.getElementById(tabId).classList.remove('hidden');

      document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.className = "tab-btn px-4 py-2 rounded-xl text-xs font-bold transition flex items-center space-x-2 text-slate-600 hover:bg-slate-100";
      });

      const btnActivo = document.querySelector(`[onclick="cambiarTab('${tabId}')"]`);
      if(btnActivo) {
        btnActivo.className = "tab-btn active px-4 py-2 rounded-xl text-xs font-bold transition flex items-center space-x-2 bg-brand-600 text-white shadow-xs";
      }

      if (tabId === 'tabEstadisticas') {
        calcularYMostrarEstadisticas();
        // Render attendance breakdown for the selected date
        const fecha = document.getElementById('inputFechaEstadisticas') && document.getElementById('inputFechaEstadisticas').value ? document.getElementById('inputFechaEstadisticas').value : APP_STATE.fechaSeleccionada;
        // ensure the date input shows current selection
        if (document.getElementById('inputFechaEstadisticas')) document.getElementById('inputFechaEstadisticas').value = fecha;
        renderEstadisticasAsistenciaPorDia(fecha);
      } else if (tabId === 'tabBajas') {
        cargarTablaBajas();
      } else if (tabId === 'tabKardex') {
        poblarSelectRapidoKardex();
      }
    }

    // Student & Group Management
    function cargarDirectorioAlumnos() {
      const tbody = document.getElementById('tbodyDirectorioAlumnos');
      tbody.innerHTML = '';

      document.getElementById('totalDirectorioCount').innerText = `${APP_STATE.alumnos.length} Alumnos Activos`;

      if (APP_STATE.alumnos.length === 0) {
        tbody.innerHTML = `<tr><td colspan="8" class="p-8 text-center text-slate-400 font-medium">No hay alumnos registrados actualmente. Agrega un alumno nuevo o impórtalos descargando la plantilla de Excel.</td></tr>`;
        return;
      }

      APP_STATE.alumnos.forEach(alumno => {
        const grupo = APP_STATE.grupos.find(g => g.id === alumno.idGrupo) || { nombre: 'Sin Asignar', carrera: 'N/A' };
        
        const tr = document.createElement('tr');
        tr.className = "hover:bg-slate-50 transition border-b border-slate-100";
        tr.innerHTML = `
          <td class="p-4 font-mono font-bold text-slate-700">${alumno.matricula}</td>
          <td class="p-4 font-bold text-slate-800">${alumno.apellidoPaterno || '-'}</td>
          <td class="p-4 font-bold text-slate-800">${alumno.apellidoMaterno || '-'}</td>
          <td class="p-4 font-bold text-slate-900">${alumno.nombre || '-'}</td>
          <td class="p-4 font-mono text-slate-500 text-3xs">${alumno.curp || '-'}</td>
          <td class="p-4 text-center">${formatearSexoBadge(alumno.sexo)}</td>
          <td class="p-4 text-slate-600 font-medium">${grupo.nombre}</td>
          <td class="p-4 text-center space-x-1 whitespace-nowrap">
            <button onclick="abrirModalCambioGrupo('${alumno.id}')" title="Cambiar de grupo" class="px-2 py-1 bg-brand-50 hover:bg-brand-100 text-brand-700 font-bold text-3xs rounded-lg border border-brand-200 transition inline-flex items-center space-x-1">
              <span>Grupo</span>
            </button>
            <button onclick="abrirModalBajaAlumno('${alumno.id}')" title="Dar de baja del sistema" class="px-2 py-1 bg-amber-50 hover:bg-amber-100 text-amber-800 font-bold text-3xs rounded-lg border border-amber-200 transition inline-flex items-center space-x-1">
              <span>Baja</span>
            </button>
            <button onclick="eliminarAlumno('${alumno.id}')" title="Eliminar definitivamente" class="px-2 py-1 bg-rose-50 hover:bg-rose-100 text-rose-700 font-bold text-3xs rounded-lg border border-rose-200 transition inline-flex items-center space-x-1">
            </button>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    // Modal & Logic: Dar de Baja Alumno
    function abrirModalBajaAlumno(idAlumno) {
      const alumno = APP_STATE.alumnos.find(a => a.id === idAlumno);
      if(!alumno) return;

      const nombreComp = obtenerNombreCompleto(alumno);

      document.getElementById('modalIdAlumnoBaja').value = alumno.id;
      document.getElementById('modalNombreAlumnoBaja').innerText = nombreComp;
      document.getElementById('modalMatriculaAlumnoBaja').innerText = `Matrícula: ${alumno.matricula} | CURP: ${alumno.curp || 'N/A'}`;
      document.getElementById('inputFechaBajaModal').value = APP_STATE.fechaSeleccionada;
      document.getElementById('txtMotivoBajaModal').value = "";

      document.getElementById('modalBajaAlumno').classList.remove('hidden');
    }

    function cerrarModalBajaAlumno() {
      document.getElementById('modalBajaAlumno').classList.add('hidden');
    }

    function confirmarBajaAlumno() {
      const idAlumno = document.getElementById('modalIdAlumnoBaja').value;
      const fechaBaja = document.getElementById('inputFechaBajaModal').value || APP_STATE.fechaSeleccionada;
      const motivo = document.getElementById('txtMotivoBajaModal').value.trim() || "Sin motivo registrado";

      const idx = APP_STATE.alumnos.findIndex(a => a.id === idAlumno);
      if(idx === -1) return;

      const alumno = APP_STATE.alumnos[idx];

      // Insert into bajas array
      APP_STATE.bajas.unshift({
        id: `BAJA-${Date.now()}`,
        idAlumno: alumno.id,
        matricula: alumno.matricula,
        apellidoPaterno: alumno.apellidoPaterno,
        apellidoMaterno: alumno.apellidoMaterno,
        nombre: alumno.nombre,
        curp: alumno.curp,
        sexo: alumno.sexo,
        idGrupoOrigen: alumno.idGrupo,
        fechaBaja: fechaBaja,
        motivo: motivo
      });

      // Remove from active students
      APP_STATE.alumnos.splice(idx, 1);

      cerrarModalBajaAlumno();
      cargarDirectorioAlumnos();
      cargarTablaBajas();
      filtrarGruposPaseLista();
      mostrarToast(`Baja de ${obtenerNombreCompleto(alumno)} registrada correctamente.`);
      try { saveAppState(); } catch(e) { console.error('persist after confirmarBajaAlumno', e); }
    }

    // Logic: Deletion of student
    function eliminarAlumno(idAlumno) {
      const alumno = APP_STATE.alumnos.find(a => a.id === idAlumno);
      if(!alumno) return;

      const nombreComp = obtenerNombreCompleto(alumno);
      const confirmar = confirm(`¿Estás seguro de BORRAR DEFINITIVAMENTE al alumno(a) "${nombreComp}"? Esta acción eliminará su registro de forma permanente.`);
      if(!confirmar) return;

      APP_STATE.alumnos = APP_STATE.alumnos.filter(a => a.id !== idAlumno);
      APP_STATE.asistencias = APP_STATE.asistencias.filter(ast => ast.idAlumno !== idAlumno);

      cargarDirectorioAlumnos();
      filtrarGruposPaseLista();
      mostrarToast(`Alumno ${nombreComp} eliminado permanentemente.`);
      try { saveAppState(); } catch(e) { console.error('persist after eliminarAlumno', e); }
    }

    // Logic: Reactivate or delete permanently from Baja table
    function reactivarAlumno(idBaja) {
      const idxBaja = APP_STATE.bajas.findIndex(b => b.id === idBaja);
      if(idxBaja === -1) return;

      const registroBaja = APP_STATE.bajas[idxBaja];

      // Re-add to active students list
      APP_STATE.alumnos.push({
        id: registroBaja.idAlumno,
        matricula: registroBaja.matricula,
        apellidoPaterno: registroBaja.apellidoPaterno,
        apellidoMaterno: registroBaja.apellidoMaterno,
        nombre: registroBaja.nombre,
        curp: registroBaja.curp,
        sexo: registroBaja.sexo,
        idGrupo: registroBaja.idGrupoOrigen
      });

      // Remove from bajas list
      APP_STATE.bajas.splice(idxBaja, 1);

      cargarDirectorioAlumnos();
      cargarTablaBajas();
      filtrarGruposPaseLista();
      mostrarToast(`Alumno ${obtenerNombreCompleto(registroBaja)} reactivado en el sistema.`);
      try { saveAppState(); } catch(e) { console.error('persist after reactivarAlumno', e); }
    }

    function eliminarRegistroBajaDefinitivo(idBaja) {
      const registro = APP_STATE.bajas.find(b => b.id === idBaja);
      if(!registro) return;

      const nombreComp = obtenerNombreCompleto(registro);
      const confirmar = confirm(`¿Borrar definitivamente el registro de baja de "${nombreComp}"?`);
      if(!confirmar) return;

      APP_STATE.bajas = APP_STATE.bajas.filter(b => b.id !== idBaja);
      cargarTablaBajas();
      mostrarToast("Registro de baja eliminado");
      try { saveAppState(); } catch(e) { console.error('persist after eliminarRegistroBajaDefinitivo', e); }
    }

    // Table Renderer: Alumnos Dados de Baja
    function cargarTablaBajas() {
      const tbody = document.getElementById('tbodyBajas');
      tbody.innerHTML = '';

      document.getElementById('totalBajasCount').innerText = `${APP_STATE.bajas.length} Bajas`;

      if(APP_STATE.bajas.length === 0) {
        tbody.innerHTML = `<tr><td colspan="7" class="p-8 text-center text-slate-400 font-medium">No se han registrado bajas de alumnos en el periodo.</td></tr>`;
        return;
      }

      APP_STATE.bajas.forEach(b => {
        const nombreComp = obtenerNombreCompleto(b);
        const tr = document.createElement('tr');
        tr.className = "hover:bg-slate-50 transition border-b border-slate-100";
        tr.innerHTML = `
          <td class="p-4 font-mono font-bold text-slate-700">${b.matricula}</td>
          <td class="p-4 font-bold text-slate-900">${nombreComp}</td>
          <td class="p-4">
            <span class="font-mono text-3xs block text-slate-500">${b.curp || '-'}</span>
            <div class="mt-0.5">${formatearSexoBadge(b.sexo)}</div>
          </td>
          <td class="p-4 text-slate-600">${obtenerNombreGrupo(b.idGrupoOrigen)}</td>
          <td class="p-4 text-center font-bold text-rose-700 font-mono bg-rose-50/50 rounded-lg">${b.fechaBaja}</td>
          <td class="p-4 text-slate-600 italic">${b.motivo}</td>
          <td class="p-4 text-center space-x-1.5 whitespace-nowrap">
            <button onclick="reactivarAlumno('${b.id}')" title="Reactivar alumno" class="px-2.5 py-1.5 bg-emerald-50 hover:bg-emerald-100 text-emerald-700 font-bold text-3xs rounded-lg border border-emerald-200 transition inline-flex items-center space-x-1">
              <span>Reactivar</span>
            </button>
            <button onclick="eliminarRegistroBajaDefinitivo('${b.id}')" title="Borrar definitivo" class="px-2.5 py-1.5 bg-rose-50 hover:bg-rose-100 text-rose-700 font-bold text-3xs rounded-lg border border-rose-200 transition inline-flex items-center space-x-1">
            </button>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    function filtrarDirectorioAlumnos() {
      const q = document.getElementById('inputBuscarAlumno').value.toLowerCase();
      const car = document.getElementById('selectFiltroCarreraDirectorio').value;
      const filtroSexo = document.getElementById('selectFiltroSexoDirectorio').value;
      const rows = document.querySelectorAll('#tbodyDirectorioAlumnos tr');

      rows.forEach((tr, index) => {
        const alumno = APP_STATE.alumnos[index];
        if(!alumno) return;
        const grupo = APP_STATE.grupos.find(g => g.id === alumno.idGrupo);

        const nombreComp = obtenerNombreCompleto(alumno).toLowerCase();
        const curpVal = (alumno.curp || '').toLowerCase();
        const matVal = (alumno.matricula || '').toLowerCase();

        const coincideTexto = nombreComp.includes(q) || matVal.includes(q) || curpVal.includes(q);
        const coincideCarrera = car === 'TODAS' || (grupo && grupo.carrera === car);
        
        const sexoNorm = (alumno.sexo || 'H').toUpperCase().trim();
        const coincideSexo = filtroSexo === 'TODOS' || 
          (filtroSexo === 'H' && (sexoNorm === 'H' || sexoNorm === 'HOMBRE' || sexoNorm === 'MASCULINO')) ||
          (filtroSexo === 'M' && (sexoNorm === 'M' || sexoNorm === 'MUJER' || sexoNorm === 'FEMENINO'));

        if(coincideTexto && coincideCarrera && coincideSexo) {
          tr.style.display = '';
        } else {
          tr.style.display = 'none';
        }
      });
    }

    // Modal: Change Group Online
    function abrirModalCambioGrupo(idAlumno) {
      const alumno = APP_STATE.alumnos.find(a => a.id === idAlumno);
      if(!alumno) return;

      document.getElementById('modalIdAlumnoCambio').value = alumno.id;
      document.getElementById('modalNombreAlumnoCambio').innerText = obtenerNombreCompleto(alumno);
      document.getElementById('modalGrupoOrigenCambio').innerText = `Grupo Actual: ${obtenerNombreGrupo(alumno.idGrupo)}`;

      const selectModal = document.getElementById('selectNuevoGrupoModal');
      selectModal.innerHTML = '';

      APP_STATE.grupos.forEach(g => {
        if(g.id !== alumno.idGrupo) {
          const opt = document.createElement('option');
          opt.value = g.id;
          opt.textContent = `${g.nombre}`;
          selectModal.appendChild(opt);
        }
      });

      document.getElementById('modalCambioGrupo').classList.remove('hidden');
    }

    function cerrarModalCambioGrupo() {
      document.getElementById('modalCambioGrupo').classList.add('hidden');
    }

    function confirmarCambioGrupo() {
      const idAlumno = document.getElementById('modalIdAlumnoCambio').value;
      const idGrupoNuevo = document.getElementById('selectNuevoGrupoModal').value;
      const motivo = document.getElementById('txtMotivoCambioModal').value || "Ajuste de grupo en línea";

      const alumno = APP_STATE.alumnos.find(a => a.id === idAlumno);
      if(!alumno) return;

      const idOrigen = alumno.idGrupo;
      alumno.idGrupo = idGrupoNuevo;

      // Record Audit History
      APP_STATE.historialCambios.unshift({
        id: `CHG-${Date.now()}`,
        idAlumno,
        idGrupoOrigen: idOrigen,
        idGrupoDestino: idGrupoNuevo,
        fecha: new Date().toLocaleString(),
        motivo
      });

      cerrarModalCambioGrupo();
      cargarDirectorioAlumnos();
      cargarHistorialCambios();
      filtrarGruposPaseLista();
      mostrarToast(`Cambio de grupo registrado para ${obtenerNombreCompleto(alumno)}`);
      try { saveAppState(); } catch(e) { console.error('persist after confirmarCambioGrupo', e); }
    }

    // Modal: New Student
    function abrirModalNuevoAlumno() {
      document.getElementById('modalNuevoAlumno').classList.remove('hidden');
    }

    function cerrarModalNuevoAlumno() {
      document.getElementById('modalNuevoAlumno').classList.add('hidden');
    }

    function guardarNuevoAlumno() {
      const matricula = document.getElementById('nuevoMatricula').value.trim();
      const apellidoPaterno = document.getElementById('nuevoApellidoPaterno').value.trim();
      const apellidoMaterno = document.getElementById('nuevoApellidoMaterno').value.trim();
      const nombre = document.getElementById('nuevoNombre').value.trim();
      const curp = document.getElementById('nuevoCurp').value.trim().toUpperCase();
      const sexo = document.getElementById('nuevoSexo').value;
      const idGrupo = document.getElementById('nuevoIdGrupo').value;

      if(!matricula || !nombre || !apellidoPaterno) {
        mostrarToast("Por favor ingresa la Matrícula, Apellido Paterno y Nombre(s)");
        return;
      }

      const nuevo = {
        id: `ALU-${Date.now()}`,
        matricula,
        apellidoPaterno,
        apellidoMaterno,
        nombre,
        curp,
        sexo,
        idGrupo
      };

      APP_STATE.alumnos.push(nuevo);
      cerrarModalNuevoAlumno();
      cargarDirectorioAlumnos();
      filtrarGruposPaseLista();
      
      // Clear inputs
      document.getElementById('nuevoMatricula').value = '';
      document.getElementById('nuevoApellidoPaterno').value = '';
      document.getElementById('nuevoApellidoMaterno').value = '';
      document.getElementById('nuevoNombre').value = '';
      document.getElementById('nuevoCurp').value = '';

      mostrarToast("Alumno inscrito con éxito");
      try { saveAppState(); } catch(e) { console.error('persist after guardarNuevoAlumno', e); }
    }

    // Generate Official Excel (.xlsx) Template with updated columns
    function descargarPlantillaExcel() {
      if (typeof XLSX === 'undefined') {
        descargarPlantillaCSV();
        return;
      }

      const datosPlantilla = [
        ["MATRICULA", "APELLIDO PATERNO", "APELLIDO MATERNO", "NOMBRE", "CURP", "SEXO", "GRUPO"],
        ["2026LOG01", "López", "García", "Matías Alexander", "LOPM030415HDFR01", "H", "1° Semestre - Lic. en Logística"],
        ["2026LOG02", "Morales", "Sánchez", "Sofía Mariana", "MORS040812MDFR02", "M", "1° Semestre - Lic. en Logística"],
        ["2026DS01", "Gómez", "Hernández", "Diego Fernando", "GOHD031120HDFR03", "H", "1° Semestre - Ing. en Desarrollo Sustentable"],
        ["2026DS02", "Ramírez", "Torres", "Camila Andrea", "RATC040210MDFR04", "M", "3° Semestre - Ing. en Desarrollo Sustentable"],
        ["2026SI01", "Torres", "Vásquez", "Lucas Emmanuel", "TOVL030905HDFR05", "H", "1° Semestre - Ing. en Seguridad Informática"]
      ];

      const wb = XLSX.utils.book_new();
      const ws = XLSX.utils.aoa_to_sheet(datosPlantilla);

      // Set column widths for proper presentation
      ws['!cols'] = [
        { wch: 15 }, // MATRICULA
        { wch: 20 }, // APELLIDO PATERNO
        { wch: 20 }, // APELLIDO MATERNO
        { wch: 25 }, // NOMBRE
        { wch: 22 }, // CURP
        { wch: 8 },  // SEXO
        { wch: 45 } // GRUPO
      ];

      XLSX.utils.book_append_sheet(wb, ws, "Alumnos_CONTROL_ESCOLAR_DES");
      XLSX.writeFile(wb, "plantilla_alumnos_educontrol.xlsx");
      mostrarToast("Plantilla oficial de Excel (.xlsx) descargada con éxito");
    }

    // Fallback CSV template generator
    function descargarPlantillaCSV() {
      const csvContent = "MATRICULA,APELLIDO PATERNO,APELLIDO MATERNO,NOMBRE,CURP,SEXO,GRUPO\n" +
          "2026LOG01,López,García,Matías Alexander,LOPM030415HDFR01,H,1° Semestre - Lic. en Logística\n" +
          "2026LOG02,Morales,Sánchez,Sofía Mariana,MORS040812MDFR02,M,1° Semestre - Lic. en Logística\n" +
          "2026DS01,Gómez,Hernández,Diego Fernando,GOHD031120HDFR03,H,1° Semestre - Ing. en Desarrollo Sustentable\n" +
          "2026DS02,Ramírez,Torres,Camila Andrea,RATC040210MDFR04,M,3° Semestre - Ing. en Desarrollo Sustentable\n" +
          "2026SI01,Torres,Vásquez,Lucas Emmanuel,TOVL030905HDFR05,H,1° Semestre - Ing. en Seguridad Informática";

      const blob = new Blob(["\uFEFF" + csvContent], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const link = document.createElement("a");
      link.setAttribute("href", url);
      link.setAttribute("download", "plantilla_alumnos_educontrol.csv");
      link.style.visibility = 'hidden';
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      mostrarToast("Plantilla CSV descargada con éxito");
    }

    // Process Excel (.xlsx, .xls) and CSV Uploads
    function procesarArchivoExcel(input) {
      const file = input.files[0];
      if(!file) return;

      document.getElementById('nombreArchivoCargado').innerText = `Archivo cargado: ${file.name}`;
      const reader = new FileReader();

      reader.onload = function(e) {
        const data = new Uint8Array(e.target.result);
        
        if (typeof XLSX !== 'undefined') {
          try {
            const workbook = XLSX.read(data, { type: 'array' });
            const firstSheetName = workbook.SheetNames[0];
            const worksheet = workbook.Sheets[firstSheetName];
            
            const jsonRows = XLSX.utils.sheet_to_json(worksheet, { header: 1 });
            alumnosAImportar = [];

            jsonRows.forEach((row, idx) => {
              if(idx === 0) {
                const primerCampo = String(row[0] || '').toLowerCase();
                if(primerCampo.includes('matricula') || primerCampo.includes('matrícula')) return;
              }

              if(row && row.length >= 4) {
                const matricula = String(row[0] || '').trim() || `2026UNI${100 + idx}`;
                const apellidoPaterno = String(row[1] || '').trim();
                const apellidoMaterno = String(row[2] || '').trim();
                const nombre = String(row[3] || '').trim();
                const curp = String(row[4] || '').trim().toUpperCase();
                let sexo = String(row[5] || 'H').trim().toUpperCase();
                sexo = (sexo.startsWith('M') && sexo !== 'MASCULINO') ? 'M' : 'H';
                
                const grupoNombre = String(row[6] || '').trim() || "1° Semestre - Lic. en Logística";

                if(nombre || apellidoPaterno) {
                  alumnosAImportar.push({ matricula, apellidoPaterno, apellidoMaterno, nombre, curp, sexo, grupoNombre });
                }
              }
            });

            mostrarVistaPreviaImportacion();
            return;
          } catch(err) {
            console.error("Error al leer con XLSX Library, intentando lectura de texto:", err);
          }
        }

        // Fallback plain text / CSV reader
        const decoder = new TextDecoder('utf-8');
        const textContent = decoder.decode(data);
        const lineas = textContent.split('\n');
        alumnosAImportar = [];

        lineas.forEach((linea, idx) => {
          if(idx === 0 && linea.toLowerCase().includes('matricula')) return;
          const cols = linea.split(',');
          if(cols.length >= 4) {
            let sexoVal = (cols[5] || 'H').trim().toUpperCase();
            sexoVal = (sexoVal.startsWith('M') && sexoVal !== 'MASCULINO') ? 'M' : 'H';

            alumnosAImportar.push({
              matricula: cols[0]?.trim() || `2026UNI${idx}`,
              apellidoPaterno: cols[1]?.trim() || "",
              apellidoMaterno: cols[2]?.trim() || "",
              nombre: cols[3]?.trim() || "",
              curp: cols[4]?.trim().toUpperCase() || "",
              sexo: sexoVal,
              grupoNombre: cols[6]?.trim() || "1° Semestre - Lic. en Logística"
            });
          }
        });

        mostrarVistaPreviaImportacion();
      };

      reader.readAsArrayBuffer(file);
    }

    // Google Sheets / Excel Text Paste Handler
    function procesarTextoPegado() {
      const txt = document.getElementById('txtPegarSheets').value.trim();
      if(!txt) {
        mostrarToast("Pega algunas celdas de Excel o Google Sheets primero");
        return;
      }

      const lineas = txt.split('\n');
      alumnosAImportar = [];

      lineas.forEach((linea, index) => {
        let cols = linea.split('\t');
        if (cols.length < 3) {
          cols = linea.split(',');
        }

        if(cols.length < 3) return;

        let matricula = cols[0] ? cols[0].trim() : `2026UNI${100 + index}`;
        let apellidoPaterno = cols[1] ? cols[1].trim() : "";
        let apellidoMaterno = cols[2] ? cols[2].trim() : "";
        let nombre = cols[3] ? cols[3].trim() : "";
        let curp = cols[4] ? cols[4].trim().toUpperCase() : "";
        let sexo = cols[5] ? cols[5].trim().toUpperCase() : "H";
        sexo = (sexo.startsWith('M') && sexo !== 'MASCULINO') ? 'M' : 'H';

        let grupoNombre = cols[6] ? cols[6].trim() : "1° Semestre - Lic. en Logística";

        if(apellidoPaterno.toLowerCase() === 'apellido paterno') return; // Skip header

        if(nombre || apellidoPaterno) {
          alumnosAImportar.push({ matricula, apellidoPaterno, apellidoMaterno, nombre, curp, sexo, grupoNombre });
        }
      });

      mostrarVistaPreviaImportacion();
    }

    function mostrarVistaPreviaImportacion() {
      const tbody = document.getElementById('tbodyVistaPreviaImportar');
      tbody.innerHTML = '';
      
      document.getElementById('seccionVistaPreviaImportacion').classList.remove('hidden');

      if (alumnosAImportar.length === 0) {
        mostrarToast("No se identificaron datos válidos de alumnos.");
        return;
      }

      alumnosAImportar.forEach(item => {
        const tr = document.createElement('tr');
        tr.className = "border-b border-slate-100 hover:bg-slate-50";
        tr.innerHTML = `
          <td class="p-3 font-mono font-bold">${item.matricula}</td>
          <td class="p-3 font-bold text-slate-800">${item.apellidoPaterno}</td>
          <td class="p-3 font-bold text-slate-800">${item.apellidoMaterno}</td>
          <td class="p-3 font-bold text-slate-800">${item.nombre}</td>
          <td class="p-3 font-mono">${item.curp}</td>
          <td class="p-3 text-center">${item.sexo}</td>
          <td class="p-3">${item.grupoNombre}</td>
        `;
        tbody.appendChild(tr);
      });
    }

    function confirmarImportacionFinal() {
      if(alumnosAImportar.length === 0) return;
      
      alumnosAImportar.forEach(item => {
        const nuevo = {
          id: `ALU-${Date.now()}-${Math.floor(Math.random()*1000)}`,
          matricula: item.matricula,
          apellidoPaterno: item.apellidoPaterno,
          apellidoMaterno: item.apellidoMaterno,
          nombre: item.nombre,
          curp: item.curp,
          sexo: item.sexo,
          idGrupo: "GRP-LOG-1" // Grupo por defecto asignado en la importación para simplificar
        };
        APP_STATE.alumnos.push(nuevo);
      });

      document.getElementById('seccionVistaPreviaImportacion').classList.add('hidden');
      alumnosAImportar = [];
      document.getElementById('txtPegarSheets').value = '';
      
      cargarDirectorioAlumnos();
      filtrarGruposPaseLista();
      mostrarToast("Importación masiva finalizada con éxito");
    }

    // Helper Kárdex
    function buscarExpedientePorInput() {
      const valor = document.getElementById('inputBuscarMatriculaKardex').value.trim().toLowerCase();
      if(!valor) return;

      const alumno = APP_STATE.alumnos.find(a => 
        a.matricula.toLowerCase() === valor || 
        (a.curp && a.curp.toLowerCase() === valor) ||
        obtenerNombreCompleto(a).toLowerCase().includes(valor)
      );

      if(alumno) {
        cargarExpedienteAlumno(alumno.id);
      } else {
        mostrarToast("No se encontró ningún alumno con esos datos");
      }
    }

    function poblarSelectRapidoKardex() {
      const select = document.getElementById('selectRapidoAlumnoKardex');
      select.innerHTML = '<option value="">-- Seleccionar Alumno --</option>';
      APP_STATE.alumnos.forEach(a => {
        const opt = document.createElement('option');
        opt.value = a.id;
        opt.textContent = `${a.matricula} - ${obtenerNombreCompleto(a)}`;
        select.appendChild(opt);
      });
    }

    function cargarExpedienteAlumno(idAlumno) {
      if(!idAlumno) return;
      const alumno = APP_STATE.alumnos.find(a => a.id === idAlumno);
      if(!alumno) return;

      document.getElementById('kardexEstadoVacio').classList.add('hidden');
      document.getElementById('kardexContenidoAlumno').classList.remove('hidden');

      document.getElementById('kardexNombreAlumno').innerText = obtenerNombreCompleto(alumno);
      document.getElementById('kardexMatriculaBadge').innerText = alumno.matricula;
      document.getElementById('kardexCurp').innerText = `CURP: ${alumno.curp || 'N/A'}`;
      
      const s = (alumno.sexo || 'H').toUpperCase().trim();
      document.getElementById('kardexSexoBadge').innerText = `SEXO: ${s}`;
      
      const grupo = APP_STATE.grupos.find(g => g.id === alumno.idGrupo);
      if(grupo) {
      document.getElementById('kardexCarreraGrupo').innerText = grupo.nombre;
      }

      // Statistics for this specific student
      const asistenciasAlumno = APP_STATE.asistencias.filter(a => a.idAlumno === idAlumno);
      document.getElementById('kardexTotalClasesBadge').innerText = `${asistenciasAlumno.length} Registros`;

      let p = 0, f = 0, o = 0;
      asistenciasAlumno.forEach(a => {
        if(a.estado === 'presente') p++;
        else if(a.estado === 'falta') f++;
        else o++;
      });

      document.getElementById('kardexTotalPresentes').innerText = p;
      document.getElementById('kardexTotalFaltas').innerText = f;
      document.getElementById('kardexTotalOtros').innerText = o;

      const totalClases = asistenciasAlumno.length;
      const pct = totalClases > 0 ? (((p + o) / totalClases) * 100).toFixed(1) : "100.0";
      document.getElementById('kardexPctAsistencia').innerText = `${pct}%`;

      // Log History
      const tbody = document.getElementById('tbodyKardexHistorial');
      tbody.innerHTML = '';

      if(asistenciasAlumno.length === 0) {
        tbody.innerHTML = `<tr><td colspan="4" class="p-4 text-center text-slate-400 font-medium">Sin historial de asistencias</td></tr>`;
      } else {
        asistenciasAlumno.sort((a,b) => new Date(b.fecha) - new Date(a.fecha)).forEach(ast => {
          const g = APP_STATE.grupos.find(gr => gr.id === ast.idGrupo);
          const tr = document.createElement('tr');
          
          let estadoB = '';
          if(ast.estado === 'presente') estadoB = '<span class="bg-emerald-100 text-emerald-800 text-3xs font-bold px-2 py-1 rounded-md border border-emerald-200">Presente</span>';
          else if(ast.estado === 'falta') estadoB = '<span class="bg-rose-100 text-rose-800 text-3xs font-bold px-2 py-1 rounded-md border border-rose-200">Falta</span>';
          else if(ast.estado === 'retardo') estadoB = '<span class="bg-amber-100 text-amber-800 text-3xs font-bold px-2 py-1 rounded-md border border-amber-200">Retardo</span>';
          else estadoB = '<span class="bg-blue-100 text-blue-800 text-3xs font-bold px-2 py-1 rounded-md border border-blue-200">Justificado</span>';

          tr.innerHTML = `
            <td class="p-4 font-mono font-bold">${ast.fecha}</td>
            <td class="p-4">${g ? g.nombre : 'N/A'}</td>
            <td class="p-4 text-center">${estadoB}</td>
            <td class="p-4 italic">${ast.observacion || '-'}</td>
          `;
          tbody.appendChild(tr);
        });
      }
    }

    function obtenerNombreGrupo(idGrupo) {
      const g = APP_STATE.grupos.find(gr => gr.id === idGrupo);
      return g ? g.nombre : 'Sin grupo asignado';
    }

    function cargarHistorialCambios() {
      const tbody = document.getElementById('tbodyHistorialCambios');
      tbody.innerHTML = '';
      
      if(APP_STATE.historialCambios.length === 0) {
        tbody.innerHTML = `<tr><td colspan="5" class="p-6 text-center text-slate-400 font-medium">No hay movimientos o cambios de grupo recientes.</td></tr>`;
        return;
      }

      APP_STATE.historialCambios.forEach(h => {
        const alumno = APP_STATE.alumnos.find(a => a.id === h.idAlumno) || APP_STATE.bajas.find(b => b.idAlumno === h.idAlumno);
        const nombreComp = alumno ? obtenerNombreCompleto(alumno) : "Alumno Eliminado";
        
        const tr = document.createElement('tr');
        tr.className = "hover:bg-slate-50 transition border-b border-slate-100";
        tr.innerHTML = `
          <td class="p-4 font-mono text-xs">${h.fecha}</td>
          <td class="p-4 font-bold text-slate-800">${nombreComp}</td>
          <td class="p-4 text-slate-500">${obtenerNombreGrupo(h.idGrupoOrigen)}</td>
          <td class="p-4 font-semibold text-brand-600">${obtenerNombreGrupo(h.idGrupoDestino)}</td>
          <td class="p-4 text-slate-600 italic">${h.motivo}</td>
        `;
        tbody.appendChild(tr);
      });
    }

    function promptCambiarFoto() {
      const url = prompt("Ingresa la URL de la nueva foto para el perfil del alumno:");
      if(url) {
        document.getElementById('kardexFotoImg').src = url;
        document.getElementById('kardexFotoImg').classList.remove('hidden');
        document.getElementById('kardexFotoFallback').classList.add('hidden');
        mostrarToast("Foto de perfil actualizada");
      }
    }
  </script>
</body>
</html>
'''