# Reporte de defectos

| ID | Título | Severidad | Requisito | Estado | Prueba que lo detecta |
|---|---|---|---|---|---|
| BUG-xx (provisional) | La API permite consultar una orden ajena | Alta | CA-12.5 | Abierto | [`test_ana_no_puede_ver_la_orden_de_luis`](../tests/api/test_seguridad_api.py#L29) |
| BUG-04 | El error de código postal muestra el nombre y el teléfono del cliente | Alta | RNF-04 | Abierto | [`test_error_de_direccion_sin_datos_personales`](../tests/web/test_regresion_nocturna.py#L17) |

---

## BUG-04 · El error de código postal muestra el nombre y el teléfono del cliente

- **Requisito** [RNF-04](../docs/requisitos.md#L232) prohíbe mostrar datos personales en los mensajes de error. [CA-10.2](../docs/requisitos.md#L150) exige un código postal de cinco dígitos.
- **Severidad alta.** Un error de validación habitual expone el nombre y el teléfono en pantalla.
- **Entorno y datos** App de pruebas local, Playwright con Chromium y cliente sintético.

**Pasos para reproducir**

1. Iniciar sesión con el cliente sintético y agregar una unidad del teclado al carrito.
2. Abrir el checkout y enviar la dirección de prueba con un código postal de tres dígitos.
3. Leer el mensaje de error que muestra el checkout.

**Resultado esperado.** La aplicación rechaza el código postal e informa del error de validación sin exponer datos personales.

**Resultado obtenido.** El mensaje de checkout muestra el nombre y el teléfono del cliente.

**Evidencia.** En la [prueba de regresión](../tests/web/test_regresion_nocturna.py#L17), la ejecución base falló al comprobar que el mensaje no incluyera el nombre. Extracto de `Actual value` de pytest con los valores redactados:

> No pudimos validar la dirección de [nombre redactado] (tel. [teléfono redactado]): el código postal debe tener 5 dígitos

---

## BUG-xx · La API permite consultar una orden ajena

- **Requisito** [CA-12.5](../docs/requisitos.md#L178) prohíbe que un cliente vea o modifique las órdenes de otro cliente.
- **Severidad alta.** Otro cliente autenticado recibe una respuesta exitosa al consultar una orden ajena. El detalle de una orden puede incluir la dirección de envío y los datos de la compra.
- **Entorno** API de pruebas local en Windows, Python 3.15.2 y pytest 9.2.0, con la base de datos reiniciada por la fixture `api`.
- **Datos de prueba** Las sesiones de `api_luis` y `api_ana` usan cuentas distintas. La orden 1 pertenece a Luis.

**Pasos para reproducir**

1. Ejecutar `pytest tests/api/test_seguridad_api.py::test_ana_no_puede_ver_la_orden_de_luis -v -rx` en el entorno de pruebas.
2. La prueba consulta la orden 1 con la sesión de Luis y verifica el `200` y el identificador de la orden como control.
3. La prueba consulta la misma orden con la sesión de Ana y comprueba que la API deniega el acceso.

**Resultado esperado.** Luis puede consultar su orden. Ana recibe un rechazo sin acceso a los datos de la orden. La prueba admite un código `4xx` porque CA-12.5 no fija uno concreto.

**Resultado obtenido.** El control de Luis pasó. La API también respondió `HTTP 200` a Ana. Pytest se detuvo en la aserción del código y la ejecución no registró el cuerpo de la respuesta.

**Evidencia.** [Prueba de autorización](../tests/api/test_seguridad_api.py#L29). Extracto de la primera ejecución, antes de aplicar `xfail(strict=True)`.

```text
E       assert 400 <= 200
E        +  where 200 = <Response [200]>.status_code
```

La ejecución posterior de la prueba individual registró `1 xfailed` por el mismo defecto.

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
