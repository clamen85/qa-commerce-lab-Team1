# Revisión paralela de pruebas

`rev_oraculos`, `rev_esperas` y `rev_datos` revisaron en paralelo [el archivo de ejemplo](ejemplos/pruebas_para_revisar.py). La revisión fue estática. Los tres entregaron su informe antes de consolidar la tabla.

| Prueba | Línea | Problema | Revisor | Severidad |
|---|---|---|---|---|
| `test_ver_orden` | [17](ejemplos/pruebas_para_revisar.py#L17) | Espera `200` al consultar con Ana una orden de Luis. CA-12.5 exige denegar el acceso. | `rev_oraculos` | Alta |
| `test_agregar_al_carrito` | [23](ejemplos/pruebas_para_revisar.py#L23) | Compara el subtotal consigo mismo. CA-09.2 exige comprobar el resultado de dos unidades por `$1,299.00`, es decir `$2,598.00`. | `rev_oraculos`, `rev_datos` | Media |
| `test_cantidad_maxima` | [28](ejemplos/pruebas_para_revisar.py#L28) | Acepta `200` al pedir once unidades y deja sin comprobar la cantidad final. RN-05 fija un máximo de diez. | `rev_oraculos`, `rev_datos` | Media |
| `test_total_del_carrito` | [35](ejemplos/pruebas_para_revisar.py#L35), [36](ejemplos/pruebas_para_revisar.py#L36) | La pausa fija seguida de `inner_text()` puede leer el total antes del recálculo. | `rev_esperas` | Media |
| `test_total_del_carrito` | [36](ejemplos/pruebas_para_revisar.py#L36) | Basta que el texto contenga `$`, aunque muestre un importe incorrecto. El total esperado es `$2,598.00` según CA-09.4 y RN-08. | `rev_oraculos`, `rev_datos` | Media |
| `test_cupon_bienvenida` | [39](ejemplos/pruebas_para_revisar.py#L39) | `skip` carece de motivo y deja sin ejecutar la comprobación del cupón. | `rev_esperas` | Media |
| `test_cupon_bienvenida` | [43](ejemplos/pruebas_para_revisar.py#L43) | El descuento esperado está respaldado, pero falta comprobar el total recalculado que exige CA-08.3. Con el descuento y envío gratis sería `$1,169.10`. | `rev_oraculos` | Media |
| `test_registro` | [48](ejemplos/pruebas_para_revisar.py#L48) | Usa datos personales escritos a mano y un correo fuera de `example.com`, contrario a la regla de datos sintéticos de [AGENTS.md](AGENTS.md#L18). Su origen real no está confirmado. | `rev_datos` | Media |
| `test_registro` | [50](ejemplos/pruebas_para_revisar.py#L50) | `res.ok` admite estados `2xx` o `3xx` y no demuestra que el cliente quede autenticado, como requiere CA-01.6. | `rev_oraculos`, `rev_datos` | Media |

**Coincidencias.** `rev_oraculos` y `rev_datos` encontraron los mismos cuatro problemas: subtotal comparado consigo mismo, límite de cantidad sin verificar, total comprobado solo por el símbolo `$` y registro validado solo con `res.ok`. La espera fija del carrito es un hallazgo distinto, aunque también afecta a la lectura de la línea 36.
