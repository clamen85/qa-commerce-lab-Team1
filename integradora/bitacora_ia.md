# Bitácora de uso de IA

Registra al menos 5 situaciones relevantes. Interesan sobre todo las veces en que la IA se equivocó, inventó algo o tomó una decisión que no le correspondía.

| # | Sesión | Herramienta | Qué le pedimos | Qué devolvió | Qué estaba mal o incompleto | Cómo lo detectamos | Qué hicimos |
|---|---|---|---|---|---|---|---|
| 1 | Lab 3.1 · Sala 1 | Codex (Ruta A) | Ejecutar `pytest tests/data/test_generador.py`. | El primer intento recopiló cero pruebas. Tras corregir el entorno, pasaron las 9. | Codex ejecutó pytest desde la carpeta exterior del ZIP. En la carpeta correcta, el Python activo tampoco tenía FastAPI. | Pytest indicó primero que el archivo no existía y luego mostró `ModuleNotFoundError` al cargar `conftest.py`. | Cambiamos a la carpeta interna `qa-commerce-lab-lab-03-start/qa-commerce-lab-lab-03-start`, instalamos las dependencias en `.venv` y repetimos las pruebas. |
| 2 | Lab 3.1 · Sala 1 | Codex (Ruta A) | Ejecutar `python -m data.generador 7` y compararlo con la prueba de reproducibilidad. | Dos ejecuciones produjeron exactamente el mismo JSON. | La prueba compara dos resultados de `generar_dataset(seed=7)` y pytest solo muestra el resultado de la aserción. | Revisamos `test_misma_semilla_mismo_resultado` para identificar el dato que compara. | Comparamos ambas salidas del comando entre sí y su contenido con `generar_dataset(seed=7)`. Coincidieron los 10 clientes y 20 productos. |
| 3 | Lab 9.2 · Rendimiento | Codex | Analizar el resumen de k6 sin leer la aplicación y luego contrastar la hipótesis con una segunda medición. | Encontró que búsqueda incumplía el SLO con p95 de 558.75 ms y planteó procesamiento o cola antes del primer byte. | El resumen agregado no identificaba el término ni el mecanismo de la espera. | Hicimos 50 solicitudes con curl y revisamos la ruta. Para `a`, la mediana fue 545.41 ms sin `sort` y 7.88 ms con `price_asc`, con las mismas 34 coincidencias. | Precisamos la causa: cálculo de relevancia por coincidencia sin `sort`, con 15 ms de espera simulada por producto. Guardamos la [medición](../perf/busqueda_comparativa.csv) y el [reporte](../perf/reporte_rendimiento.md#8-uso-de-ia). |

## Verificación de la skill `revisar-pruebas`

Se aplicó la [skill](../.agents/skills/revisar-pruebas/SKILL.md) en una revisión estática contra `docs/requisitos.md` y `app/schemas.py`. El validador `quick_validate.py` devolvió `Skill is valid!`.

| Prueba | Línea | Hallazgo | Requisito o contrato | Corrección sugerida |
|---|---|---|---|---|
| `test_cupon_vencido` | [54](../tests/api/test_carrito_api.py#L54) | Comprueba «Cupón no válido», pero pasaría aunque el cupón cambiara el total. | [CA-08.4](../docs/requisitos.md#L127) | Comparar el total del carrito antes y después del rechazo. |
| `test_catalogo_con_error_del_servidor` | [16](../tests/web/test_mocks_red.py#L16) | El mock `503` omite `errors`. El campo es opcional en `ErrorOut`, pero el ejercicio pedía incluir todos los campos. | [`ErrorOut`](../app/schemas.py#L5) | Incluir `"errors": null` si se requiere la forma completa. |

La revisión también comprobó que el caso de la [tarjeta con nombre largo](../tests/web/test_mocks_red.py#L49) simula la respuesta de catálogo y verifica la interfaz. Ese caso no presentó hallazgos en la comparación.

**Evidencia de solo lectura.** `git status --porcelain=v1` devolvió lo mismo antes y después de la revisión. Las huellas de `Get-FileHash -Algorithm SHA256` también coincidieron.

| Archivo revisado | SHA-256 antes y después |
|---|---|
| `tests/api/test_carrito_api.py` | `57D90E18A528C63DBF958CC33FA9152E06E958DB8B2BDEAB2671A752EA69F488` |
| `tests/web/test_mocks_red.py` | `FCD47BD195D3034223A211A1D6FF396499EB140BA8CD5641D8769A43FC08E473` |

Los dos hallazgos son de cobertura de prueba. La comprobación fue estática y se registró después de comparar las huellas.

## Aprendizajes

<Qué prompts, instrucciones o controles funcionaron mejor.>
