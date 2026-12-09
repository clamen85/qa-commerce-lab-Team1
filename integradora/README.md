# Kit de QA asistido por IA — Equipo 1

**Área A · Cuentas y sesión.** Registro, inicio de sesión y gestión de la sesión del cliente.

## Integrantes

- Maria Teresa Cadena Mejia
- Claudia Mendez Medina
- Jorge Alanis Vazquez

## Cómo ejecutar el kit

Extrae el ZIP y abre PowerShell en la carpeta que contiene `requirements-dev.txt`. Con Python 3.10 o superior, crea el entorno e instala las dependencias y Chromium.

```powershell
python -m venv .venv
$qaPython = '.\.venv\Scripts\python.exe'
& $qaPython -m pip install -r requirements-dev.txt
& $qaPython -m playwright install chromium
```

En macOS o Linux, usa `./.venv/bin/python` en lugar de `& $qaPython`. Para ejecutar las pruebas del Área A, usa los comandos siguientes desde la raíz. Las fixtures de API y web levantan su propio servidor y preparan los datos sintéticos.

```powershell
# Datos reproducibles
& $qaPython -m pytest tests/data/test_generador.py -v

# Web E2E del Área A
& $qaPython -m pytest tests/web/test_area_a.py tests/web/test_login.py -v

# API del Área A y validación OpenAPI
& $qaPython -m pytest tests/api/test_area_A.py -v

# Smoke mobile web del Área A
& $qaPython -m pytest tests/web/test_mobile_web.py::test_login_en_el_telefono -v

# Screen Objects contra los árboles XML guardados, sin emulador
& $qaPython -m pytest tests/mobile/test_pantallas_arbol.py -v

# Suite completa del repositorio
& $qaPython -m pytest
```

Para ejecutar el smoke Android nativo, inicia un emulador Android y Appium con el driver UiAutomator2. Después ejecuta `& $qaPython -m pytest tests/mobile/test_smoke_movil.py -v`. Los pasos para usar el APK están en la [guía móvil](../mobile/README.md).

### Aplicación local y rendimiento

Para usar la aplicación o ejecutar las pruebas de carga, inicia el servidor local en una terminal y déjalo abierto. El catálogo está en `http://localhost:8000` y la documentación de API en `http://localhost:8000/docs`.

```powershell
& $qaPython -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Con k6 instalado, ejecuta en una segunda terminal, también desde la raíz:

```powershell
k6 run perf/smoke.js
k6 run --summary-export perf/resultados/resumen.json perf/catalogo.js
k6 run --summary-export perf/resultados/area_A.json perf/area_A.js
```

La prueba de catálogo registra un incumplimiento si la búsqueda supera el umbral. Los objetivos y la comparación de mediciones están en el [SLO](../perf/slo.md) y el [reporte de rendimiento](../perf/reporte_rendimiento.md).

## Entregables

| Componente | Evidencia |
|---|---|
| Estrategia y matriz | [Riesgos, trazabilidad, escenarios Gherkin y preguntas para negocio](estrategia.md) |
| Biblioteca de prompts | [Prompts usados, versiones y resultados](../prompts/README.md) |
| Datos sintéticos | [Generador con semilla](../data/generador.py) y [casos inválidos y de frontera](../data/frontera.py) |
| Pruebas web E2E | [Registro](../tests/web/test_area_a.py) e [inicio y cierre de sesión](../tests/web/test_login.py) |
| Pruebas de API | [Casos del Área A y validación de respuestas](../tests/api/test_area_A.py) |
| Prueba móvil | [Smoke de inicio de sesión en mobile web](../tests/web/test_mobile_web.py#L21) con Pixel 7 emulado en Chromium |
| Flujo con Codex | [Skill propia](../.agents/skills/revisar-pruebas/SKILL.md), [evidencia de uso](evidencia_skill.md), [comentarios del revisor](../triage_codex.md#revisor) y [diff revisado](triage_regresion_nocturna.patch) |

## Registros complementarios

- [Reporte de defectos](defectos.md)
- [Bitácora de uso de IA](bitacora_ia.md)
- [Política de uso de IA](politica_ia.md)
