# Reporte de defectos

| ID | Título | Severidad | Requisito | Estado | Prueba que lo detecta |
|---|---|---|---|---|---|
| — | Sin defectos de la aplicación en esta ejecución | — | — | — | — |

---

## Ejecución del área E

**Entorno:** Windows, Playwright con Chromium, Python 3.15.2 y pytest 9.2.0.

```powershell
.\.venv\Scripts\python.exe -m pytest tests/web/test_area_e.py --tracing retain-on-failure --output test-results/area-e --basetemp test-results/area-e-tmp
```

**Resultado final:** `2 passed in 12.94s`.

| Escenario | Requisitos | Resultado verificado |
|---|---|---|
| Abrir una orden desde el historial | CA-12.1 y CA-12.2 | La orden #1 apareció como `Pagada` y el detalle mostró el producto y la cantidad. |
| Cancelar una orden recién pagada | CA-12.3, CA-12.4 y RN-09 | Se aceptó el diálogo. La orden cambió a `Cancelada` y las existencias pasaron de 25 a 26. |

**Incidencia de prueba:** la primera ejecución falló al buscar la celda `Pagada`. En la reproducción, la traza confirmó que la celda y el enlace `#1` estaban en la misma fila. El filtro buscaba una tabla dentro de esa fila. Se corrigió el localizador y las dos pruebas pasaron con las mismas aserciones y tiempos de espera.

**Evidencia:** [pruebas del área E](../tests/web/test_area_e.py), [requisitos](../docs/requisitos.md) y [traza local de la reproducción](../test-results/repro-area-e-a07148a9/tests-web-test-repro-area-e-a07148a9-py-test-luis-abre-el-detalle-desde-sus-ordenes-chromium/trace.zip).

---

## Plantilla para futuros defectos

- **Requisito:** <HU/CA/RN>
- **Severidad:** <y por qué>
- **Entorno:** <web, API o móvil; navegador; versión>
- **Datos de prueba:** <usuario, productos, cupón…>

**Pasos para reproducir**

1. 
2. 

**Resultado esperado:**

**Resultado obtenido:**

**Evidencia:** <captura, traza de Playwright, respuesta de la API, log>
