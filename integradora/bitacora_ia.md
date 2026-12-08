# Bitácora de uso de IA

Registra al menos 5 situaciones relevantes. Interesan sobre todo las veces en que la IA se equivocó, inventó algo o tomó una decisión que no le correspondía.

| # | Sesión | Herramienta | Qué le pedimos | Qué devolvió | Qué estaba mal o incompleto | Cómo lo detectamos | Qué hicimos |
|---|---|---|---|---|---|---|---|
| 1 | Lab 3.1 · Sala 1 | Codex (Ruta A) | Ejecutar `pytest tests/data/test_generador.py`. | El primer intento recopiló cero pruebas. Tras corregir el entorno, pasaron las 9. | Codex ejecutó pytest desde la carpeta exterior del ZIP. En la carpeta correcta, el Python activo tampoco tenía FastAPI. | Pytest indicó primero que el archivo no existía y luego mostró `ModuleNotFoundError` al cargar `conftest.py`. | Cambiamos a la carpeta interna `qa-commerce-lab-lab-03-start/qa-commerce-lab-lab-03-start`, instalamos las dependencias en `.venv` y repetimos las pruebas. |
| 2 | Lab 3.1 · Sala 1 | Codex (Ruta A) | Ejecutar `python -m data.generador 7` y compararlo con la prueba de reproducibilidad. | Dos ejecuciones produjeron exactamente el mismo JSON. | La prueba compara dos resultados de `generar_dataset(seed=7)` y pytest solo muestra el resultado de la aserción. | Revisamos `test_misma_semilla_mismo_resultado` para identificar el dato que compara. | Comparamos ambas salidas del comando entre sí y su contenido con `generar_dataset(seed=7)`. Coincidieron los 10 clientes y 20 productos. |

## Aprendizajes

<Qué prompts, instrucciones o controles funcionaron mejor.>
