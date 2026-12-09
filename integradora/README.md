# Kit de QA asistido por IA — Equipo 1

**Área A · Cuentas y sesión.** Registro, inicio de sesión y gestión de la sesión del cliente.

## Cómo ejecutar el kit

Desde la raíz, instala `requirements-dev.txt` en el entorno Python del proyecto. Las fixtures de API y web inician el servidor de pruebas y preparan los datos sintéticos.

```text
python -m playwright install chromium

# Datos reproducibles
python -m pytest tests/data/test_generador.py -v

# Web E2E del Área A
python -m pytest tests/web/test_area_a.py tests/web/test_login.py -v

# API del Área A y validación OpenAPI
python -m pytest tests/api/test_area_A.py -v

# Smoke mobile web del Área A
python -m pytest tests/web/test_mobile_web.py::test_login_en_el_telefono -v
```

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
