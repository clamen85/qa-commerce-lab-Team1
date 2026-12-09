# Evidencia de la skill `revisar-pruebas`

## Revisión de seguridad y mocks web

El comando se ejecutó desde la raíz en una sola línea de PowerShell, con el prompt entre comillas simples. PowerShell bloqueó el inicializador `codex.ps1`. La variante `codex.cmd` recibió el prompt literal, confirmó `sandbox: read-only` y luego perdió la conexión por WebSocket y HTTPS. La CLI no generó un informe. Se aplicó la [skill](../.agents/skills/revisar-pruebas/SKILL.md) en esta sesión mediante análisis estático y se guardó el resultado abajo. No se ejecutó pytest ni se modificaron las pruebas.

### `tests/api/test_seguridad_api.py`

| Prueba | Línea | Problema | Severidad | Requisito | Corrección |
|---|---|---|---|---|---|
| `test_ana_no_puede_ver_la_orden_de_luis` | [40](../tests/api/test_seguridad_api.py#L40) | Usa dos usuarios y un control positivo con Luis. La comprobación de datos de la orden solo examina claves de primer nivel, así que podría pasar aunque el rechazo incluyera datos en el mensaje o en campos anidados. | Alta | [CA-12.5](../docs/requisitos.md#L178) | Conservar el control y comprobar que el rechazo no expone datos de la orden en ninguna parte del cuerpo. |
| `test_login_devuelve_el_mismo_mensaje_con_credenciales_incorrectas` | [50](../tests/api/test_seguridad_api.py#L50), [51](../tests/api/test_seguridad_api.py#L51) | Los dos intentos deben devolver el mismo código y `detail`. La prueba pasaría si un campo adicional revelara si el correo está registrado. | Media | [CA-02.2](../docs/requisitos.md#L56) | Comparar el código y el cuerpo JSON completo de ambos errores, conservando la comprobación del mensaje literal. |
| `test_pago_rechazado_no_expone_datos_de_tarjeta` | [85](../tests/api/test_seguridad_api.py#L85) | La prueba busca el número completo con espacios o sin separadores. No detectaría el mismo número con guiones en los detalles del error. | Alta | [RNF-04](../docs/requisitos.md#L232) | Inspeccionar los valores del JSON de error y normalizar separadores al buscar el número completo. |
| `test_carrito_rechaza_cantidad_superior_a_diez` | [117](../tests/api/test_seguridad_api.py#L117), [121](../tests/api/test_seguridad_api.py#L121) | Exige `400` y un carrito vacío. El código y el estado exacto posterior son ambiguos en el requisito, que fija un máximo de diez unidades. | Media | [CA-06.2](../docs/requisitos.md#L101), [RN-05](../docs/requisitos.md#L190) | Comprobar que la cantidad no supera diez unidades. Exigir el código y el estado exactos si un contrato aprobado los define para este caso. |
| `test_token_invalido` | [18](../tests/api/test_seguridad_api.py#L18) | La prueba cita CA-06.4, que trata sobre conservar el carrito entre sesiones. El contrato de la consulta del carrito documenta el `401`. | Baja | [CA-06.4](../docs/requisitos.md#L103), [contrato de `GET /api/cart`](../app/routes/cart.py#L72) | Sustituir la referencia de persistencia por la referencia al contrato. |

### `tests/web/test_mocks_red.py`

| Prueba | Línea | Problema | Severidad | Requisito | Corrección |
|---|---|---|---|---|---|
| `test_catalogo_con_error_del_servidor` | [16](../tests/web/test_mocks_red.py#L16) | El mock `503` omite `errors`. El esquema admite la omisión, pero el ejercicio pide incluir todos los campos. La prueba sí comprueba el aviso en la interfaz. | Baja | [`ErrorOut`](../app/schemas.py#L5) y criterio de completitud del ejercicio | Incluir `"errors": null` en el JSON simulado. |

### Comprobación

- Las dos tablas tienen las seis columnas pedidas. Se contrastó cada cita con su fuente y se marcó como ambiguo el comportamiento que el requisito no define.
- Los hallazgos describen limitaciones observables en las pruebas. No se encontraron esperas fijas, uso de datos reales, expectativas copiadas de respuestas observadas ni mocks que sustituyan el comportamiento de interfaz.
- Las huellas SHA-256 de los dos archivos de prueba se mantuvieron. `git status --short` incluyó la skill, `AGENTS.md` y este informe. También mostró un cambio que ya existía en `integradora/bitacora_ia.md`.

---

## Revisión anterior del carrito

## Ejecución

Se inició `codex exec -s read-only -o integradora/evidencia_skill.md` desde la raíz del repositorio con un prompt para aplicar `revisar-pruebas` a `tests/api/test_carrito_api.py` y `tests/web/test_mocks_red.py`. La CLI confirmó `sandbox: read-only`, pero perdió la conexión con el servicio y no generó un informe. La revisión automática de permisos rechazó el reintento con acceso de red por la posible transferencia de contenido del repositorio.

Los hallazgos siguientes proceden de la revisión estática de esos archivos con las instrucciones de la [skill](../.agents/skills/revisar-pruebas/SKILL.md), los [requisitos](../docs/requisitos.md) y los [esquemas](../app/schemas.py). No se ejecutó pytest.

| Prueba | Línea | Problema | Severidad | Requisito | Corrección |
|---|---|---|---|---|---|
| `test_cantidad_cero_elimina_el_producto` | [45](../tests/api/test_carrito_api.py#L45) | Ignora el resultado de agregar el producto. Si el alta falla y el cambio a cero devuelve un carrito ya vacío, la aserción puede pasar sin demostrar que se eliminó nada. | Media | [CA-07.3](../docs/requisitos.md#L114) | Antes de modificar la cantidad, comprobar que el alta fue exitosa y que ese producto figuraba con dos unidades. |
| `test_cupon_vencido` | [54](../tests/api/test_carrito_api.py#L54) | Comprueba el código y «Cupón no válido», pero pasaría si el cupón rechazado alterara el total del carrito. | Media | [CA-08.4](../docs/requisitos.md#L127) | Comparar el total del carrito antes y después de intentar aplicar el cupón. |
| `test_mas_unidades_que_el_stock` | [41](../tests/api/test_carrito_api.py#L41) | Un `409` por otro conflicto también satisface la prueba. La aserción no comprueba que el producto esté disponible ni que se rechace específicamente la cantidad que supera las existencias. | Media | [CA-06.2](../docs/requisitos.md#L101), [RN-05](../docs/requisitos.md#L190) | Verificar las existencias de la fixture, usar como control una cantidad dentro del stock y comprobar el estado del carrito tras el rechazo. El texto exacto del error es ambiguo en el requisito. |
| `test_catalogo_con_error_del_servidor` | [16](../tests/web/test_mocks_red.py#L16) | El cuerpo simulado omite `errors`. `ErrorOut` permite omitirlo, pero el ejercicio exige incluir todos los campos. | Baja | [`ErrorOut`](../app/schemas.py#L5) y criterio de completitud del ejercicio | Incluir `"errors": null` en el JSON simulado. |

Los archivos revisados conservaron sus huellas SHA-256. El único archivo escrito para esta revisión fue este informe.
