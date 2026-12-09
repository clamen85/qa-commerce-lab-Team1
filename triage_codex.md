# Triage de la regresión nocturna web

## Analista

La ejecución inicial desde la raíz con `../qa-commerce-lab/.venv/Scripts/python.exe -m pytest tests/web/test_regresion_nocturna.py -v` terminó con `2 failed, 1 passed in 22.61s`.

| Prueba | Categoría | Evidencia | Requisito | Acción sugerida |
|---|---|---|---|---|
| `test_error_de_direccion_sin_datos_personales` | Defecto del producto | Falló en la ejecución inicial. El error de código postal mostró el nombre y el teléfono del cliente sintético. El [código del checkout](app/routes/orders.py#L59) confirma que el mensaje incorpora esos datos. | [RNF-04](docs/requisitos.md#L232) | Conservar las aserciones, registrar el defecto y marcarlo con `xfail(strict=True)`. |
| `test_subtotal_con_tres_teclados` | Defecto de la prueba | Falló en la ejecución inicial. El esperado era `$3,987.00`; tres unidades a [$1,299.00 según la semilla](app/seed.py#L14) suman `$3,897.00`, que fue el importe obtenido. | [CA-09.2](docs/requisitos.md#L138) | Corregir el subtotal esperado. |
| `test_total_tras_cambiar_cantidad` | Inestable | Pasó en la ejecución inicial. En tres ejecuciones aisladas del nodo con `-v --tb=short`, pasó dos veces y falló una al leer `$1,299.00` en vez de `$2,598.00`. El [resumen se difiere entre 300 y 1500 ms](app/static/app.js#L254), mientras la prueba leía de inmediato tras una pausa fija de 1200 ms. | [CA-07.1](docs/requisitos.md#L112), [CA-07.4](docs/requisitos.md#L115), [CA-09.4](docs/requisitos.md#L140), [RN-08](docs/requisitos.md#L193) | Esperar el total de `$2,598.00` mediante una aserción de Playwright. |

## Automation

- Conservó las aserciones de privacidad, añadió `xfail(strict=True)` y registró [BUG-04](integradora/defectos.md#L10) con evidencia redactada.
- Corrigió el [subtotal esperado](tests/web/test_regresion_nocturna.py#L33) a `$3,897.00` a partir del precio unitario de la semilla.
- Sustituyó la espera fija y la lectura inmediata por [`expect(carrito.total).to_have_text("$2,598.00")`](tests/web/test_regresion_nocturna.py#L45). No añadió reintentos ni aumentó el tiempo de espera.
- Ejecutó la suite modificada con el intérprete solicitado. Resultado `2 passed, 1 xfailed in 15.68s`, código de salida `0`.

## Revisor

**Veredicto: aprobar.** El revisor comparó la suite y el registro de defectos con las copias tomadas antes del triage. El [diff revisado](integradora/triage_regresion_nocturna.patch) conserva esa comparación con rutas relativas al repositorio.

| Archivo | Comentario del revisor |
|---|---|
| [Suite nocturna](tests/web/test_regresion_nocturna.py#L13) | Las aserciones de privacidad se conservan y el `xfail(strict=True)` cita BUG-04 y RNF-04. |
| [Registro de defectos](integradora/defectos.md#L10) | BUG-04 incluye los pasos y la evidencia con los valores redactados. |
| [Subtotal esperado](tests/web/test_regresion_nocturna.py#L33) | `$3,897.00` corresponde a tres unidades a `$1,299.00`, según CA-09.2. |
| [Total tras cambiar la cantidad](tests/web/test_regresion_nocturna.py#L45) | Se conserva `$2,598.00` y se espera el texto con Playwright, sin reintentos ni un tiempo de espera mayor. |

El revisor no encontró comentarios bloqueantes ni cambios del triage en `app/` o `mobile/`.

## Salida de pytest

Repetición del revisor desde la raíz con `../qa-commerce-lab/.venv/Scripts/python.exe -m pytest tests/web/test_regresion_nocturna.py -v -rx`. Se desactivó la caché y se omitió el traceback para no volcar los valores del mensaje de privacidad.

```text
tests/web/test_regresion_nocturna.py::test_error_de_direccion_sin_datos_personales[chromium] XFAIL [ 33%]
tests/web/test_regresion_nocturna.py::test_subtotal_con_tres_teclados[chromium] PASSED [ 66%]
tests/web/test_regresion_nocturna.py::test_total_tras_cambiar_cantidad[chromium] PASSED [100%]
======================== 2 passed, 1 xfailed in 16.66s =========================
```

Pytest terminó con código de salida `0`. El defecto de privacidad sigue abierto.
