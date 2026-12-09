# Biblioteca de prompts del Equipo 1

Los identificadores y las versiones corresponden a encargos usados durante el proyecto. Para P1, P4 y P5 se conserva el resultado en la [estrategia](../integradora/estrategia.md), pero el repositorio no conserva los textos originales.

## DAT-01 · v1.0 · Verificar el generador

Encargo registrado en la [bitácora](../integradora/bitacora_ia.md#L7).

```text
Ejecutar pytest tests/data/test_generador.py.
```

- **Funcionó.** Pasaron las nueve pruebas al usar la raíz y el entorno virtual correctos.
- **Falló al principio.** En la carpeta exterior del ZIP no se encontró la suite y el otro intérprete no tenía FastAPI.

## DAT-02 · v1.0 · Verificar la semilla

Encargo registrado en la [bitácora](../integradora/bitacora_ia.md#L8).

```text
Ejecutar python -m data.generador 7 y compararlo con la prueba de reproducibilidad.
```

- **Funcionó.** Dos ejecuciones con la semilla 7 produjeron el mismo JSON.
- **Límite.** La salida de pytest no mostraba los datos. Se compararon también las dos salidas del comando con el dataset de la función.

## API-01 · v1.0 · Diseñar casos negativos

Prompt usado en la sesión de diseño de API, con saltos de línea normalizados.

```text
Meta: propón un plan de pruebas negativas para la API de QA Commerce Lab.
Fuentes: docs/requisitos.md, tests/api/conftest.py y app/schemas.py.
Cubre:
- Autorización (OWASP API1): api_ana y api_luis; la orden 1 es de Luis.
- Autenticación (OWASP API2): tokens y respuestas del login.
- Mensajes de error sin datos personales (RNF-04).
- Entradas inválidas: tipos, campos faltantes y valores fuera de rango.
Entrega una tabla: caso, petición, resultado esperado, requisito y control.
Límites: no escribas archivos y no consultes la respuesta actual de la API para decidir el resultado esperado. Si el requisito no lo dice, escribe «ambiguo».
Verificación: cada resultado esperado cita el requisito de donde sale.
Alto: entrega la tabla y espera.
```

- **Funcionó.** La tabla incluyó un control por caso y señaló detalles de respuesta que quedaban ambiguos.
- **Requirió otra revisión.** El primer borrador también incluía casos respaldados solo por el esquema. Para aprobar seis, se pidió conservar los resultados respaldados por `docs/requisitos.md`.

## REV-01 · v1.0 · Auditar la suite de seguridad

```text
Usa $revisar-pruebas para revisar tests/api/test_seguridad_api.py
```

- **Funcionó.** La skill produjo la tabla de hallazgos con evidencia por línea. La huella del archivo revisado permaneció igual.
- **Falló el transporte de la CLI.** Inició en solo lectura, pero perdió la conexión. El informe se generó en la sesión y documentó esa diferencia. [Evidencia](../integradora/evidencia_skill.md)

## TRI-01 · v1.0 · Clasificar y corregir la regresión nocturna

```text
Las pruebas de tests/web/test_regresion_nocturna.py fallaron anoche. Para ejecutar pytest usa ../qa-commerce-lab/.venv/Scripts/python -m pytest. Primero pide al agente analista que clasifique cada falla con evidencia. Después pide al agente automation que actúe según esa clasificación, respetando AGENTS.md. Al final pide al agente revisor que revise el diff. Muestra la tabla del analista, el resumen de cambios, el veredicto del revisor y la salida de pytest.
```

- **Funcionó.** La separación de roles distinguió un defecto del producto, un error en la prueba y una prueba intermitente. El revisor verificó el cambio y repitió pytest.
- **Límite.** La primera ejecución pasó el caso intermitente. Hubo que repetirlo para observar el fallo y confirmar el diagnóstico. [Triage](../triage_codex.md)
