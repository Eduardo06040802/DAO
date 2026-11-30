# Plan Académico ISI · UTN-FRC (Plan 2023)

Plataforma web de seguimiento y planificación académica (React + TypeScript + Vite, sin backend).

## Usar
- **Sin instalar nada:** abrí `dist/index.html` servido por cualquier servidor estático (el guardado usa `localStorage`, que requiere http/https; con `file://` algunos navegadores lo bloquean). Ej.: `cd dist && python3 -m http.server 8080` y abrir http://localhost:8080
- **Desarrollo:** `npm install && npm run dev` · **Build:** `npm run build` (genera un único `dist/index.html`) · **Tests:** `npm test` (motor) y `npm run build && node tests/e2e.cjs` (interfaz, Playwright).
- **Desplegar:** subir `dist/index.html` a GitHub Pages, Netlify, etc.

## Estructura (`src/`)
- `data/plan2023.ts` — datos OFICIALES del plan (único archivo a editar si cambia el plan).
- `store/` — datos PERSONALES (estado, ajustes, escenarios, planificación), persistencia, respaldos.
- `engine/` — `core` (correlatividades), `credits`, `hours`, `electives` (combinaciones), `analyze` (indicadores), `finals` (recomendador), `simulator`, `planner`, `assistant`, `bottlenecks`.
- `export/` — reportes PDF/Excel/CSV. `ui/` — páginas y componentes.

## Supuestos (editables en Configuración)
1. Columna «Regular» = para cursar, regular o aprobada; columna «Aprobada» = para cursar, aprobada. Para rendir se exige aprobar ambas (criterio UTN habitual; el PDF lo explicita sólo para Seminario y Proyecto Final).
2. El PDF no trae horas de las electivas ni horas totales: la «carga horaria» se toma como semanal; las totales son estimadas (semanas configurables); las horas de electivas las cargás vos.
3. La normativa de la excepción de 30 hs no está en los documentos: sólo se sigue el umbral horario y una lista propia de requisitos.
4. Práctica Profesional Supervisada: casilla en Configuración (condición para Proyecto Final).
