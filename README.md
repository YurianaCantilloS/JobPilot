# JobPilot

Panel personal para seguir una búsqueda de empleo remoto: ofertas encontradas, postulaciones enviadas, CV adaptado a cada vacante y estado de cada proceso. Las postulaciones y los CV los prepara un asistente de IA (Claude) en rondas diarias.

## Vista previa

![JobPilot — Tablero de postulaciones con datos de ejemplo](vista-previa.svg)

Vista ilustrada del software basada en su interfaz, con datos de ejemplo.

[Ver proyecto en línea](https://jobpilot-seven-omega.vercel.app)

## Qué incluye

- `panel/index.html`: el panel (HTML, CSS y JS en un solo archivo). Tablero por estado, vista LinkedIn vs. otras plataformas, detalle de cada postulación en ventana flotante y visor del CV.
- `datos/`: los datos que lee el panel. `postulaciones.ejemplo.js` trae datos de ejemplo; los datos reales (`postulaciones.js` y `.json`) no se suben.
- `cv/herramientas/generar_cv.py`: genera un CV en PDF de una página con la misma plantilla a partir de un JSON (ReportLab).
- `cv/herramientas/sincronizar_panel.py`: convierte la base de datos del panel en línea en `datos/postulaciones.js`.
- `cv/herramientas/make_local_panel.py`: convierte el panel en línea en la versión local.

## Uso

1. Copia `datos/postulaciones.ejemplo.js` como `datos/postulaciones.js` (o genera el tuyo con `sincronizar_panel.py`).
2. Abre `panel/index.html` en el navegador.
3. Para crear un CV: `python3 cv/herramientas/generar_cv.py datos_cv.json salida.pdf` (requiere `pip install reportlab`).

## Privacidad

Los CV, los datos personales y el historial real de postulaciones están en `.gitignore` y no forman parte del repositorio.
