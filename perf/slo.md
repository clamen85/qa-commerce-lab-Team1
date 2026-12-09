# SLO del catálogo, del carrito y del login · Equipo 1

Los valores de este documento que no figuran en los requisitos son propuestas para un piloto. Las preguntas al final identifican las decisiones pendientes de negocio.

## El requisito

**[RNF-01](../docs/requisitos.md#L229)** exige que las páginas del catálogo y del carrito carguen en menos de 2 segundos.

Para comprobarlo hay que definir la carga y la mezcla de operaciones, el percentil o porcentaje de cumplimiento, el inicio y el fin de la carga, y la ventana de medición. También hay que acordar el entorno, los datos, el estado de la caché y el tratamiento de las solicitudes que fallan o no llegan a iniciarse.

## Carga de página en navegador

**SLI propuesto.** Porcentaje de navegaciones de cada página cuyo contenido queda visible y listo para usarse en menos de 2 segundos. Medir desde el inicio de la navegación hasta estos puntos:

- **Catálogo.** Se ve el contenido inicial con nombre, precio, disponibilidad e imágenes del primer viewport y se puede interactuar con la página. Si no hay resultados, se ve el mensaje correspondiente. [CA-03.1](../docs/requisitos.md#L67), [CA-04.5](../docs/requisitos.md#L82)
- **Carrito.** Con una sesión ya iniciada, se ven los artículos y el desglose de importes. Si está vacío, se ve el aviso y el control de checkout está deshabilitado. [CA-07.5](../docs/requisitos.md#L116), [CA-09.1](../docs/requisitos.md#L137)

**SLO propuesto.** En una ventana de 60 segundos de carga sostenida, al menos el 95 % de las navegaciones de **cada página** completan la carga en menos de 2 segundos. El denominador incluye navegaciones fallidas o expiradas. Para el piloto, medir una navegación de navegador por segundo, alternando catálogo y carrito, mientras se aplica en paralelo la carga de API descrita abajo. El umbral de 2 segundos viene de RNF-01. La definición de carga, el 95 %, la frecuencia y la ventana están pendientes de aprobación (preguntas 1–4).

## SLI y SLO por endpoint

Los objetivos de API son diagnósticos del piloto. Para la latencia, medir desde el envío de la solicitud hasta recibir el cuerpo completo de una respuesta exitosa. Aplicar los escenarios simultáneamente durante los mismos **60 segundos** de carga sostenida. Cada navegación sintética de API solicita un listado y luego un detalle.

| Endpoint | SLI (qué se mide) | SLO (meta) | Carga de referencia | Origen |
|---|---|---|---|---|
| `GET /api/products` (listado) | p95 de latencia de las respuestas `200` del listado sin búsqueda. | p95 **< 300 ms**. | 10 navegaciones de API/s, una solicitud de listado por navegación. | Presupuesto propuesto para contribuir a RNF-01 (preguntas 1, 2 y 5). |
| `GET /api/products/{id}` (detalle) | p95 de latencia de las respuestas `200` al consultar productos existentes. | p95 **< 250 ms**. | Un detalle por cada una de las 10 navegaciones de API/s. | Presupuesto propuesto para el flujo de CA-05.1 (preguntas 1, 2 y 5). |
| `GET /api/products?search=…` (búsqueda) | p95 de latencia de las respuestas `200`, tanto con resultados como con lista vacía. | p95 **< 400 ms**. | 5 búsquedas/s adicionales, con términos variados. | Presupuesto propuesto para los flujos de CA-04.1 y CA-04.5 (preguntas 1, 2 y 5). |
| Errores de API (todos los escenarios del piloto) | Solicitudes fallidas ÷ solicitudes iniciadas × 100. Contar fallos de red, timeouts, `5xx` y otros estados inesperados. | **< 1 %** de errores en el agregado. | La misma mezcla de listado, detalle y búsqueda. | Propuesta del piloto (pregunta 6). |

Un `404` solo es esperado si el caso se identificó de antemano como consulta de un ID inexistente. Un `404` para un producto previsto como existente cuenta como error. Un `200` con lista vacía es una búsqueda válida. Las llegadas programadas que no se inicien se informan por separado. Si se pierden llegadas, no se concluye que los SLO se cumplen con toda la carga prevista.

## Login del Área A

[CA-02.1](../docs/requisitos.md#L55) exige que las credenciales correctas autentiquen al cliente. Los objetivos de rendimiento del login son propuestas del piloto (pregunta 7). El escenario [del Área A](area_A.js) envía **2 solicitudes por segundo durante 60 segundos** a `POST /api/auth/login` con una cuenta sintética del seed, sin reutilizar conexiones. La carga se ejecuta por separado de la del catálogo.

| SLI del login | SLO propuesto |
|---|---|
| p95 de `http_req_duration` de los intentos de login del escenario. | **< 300 ms** durante la ventana de 60 segundos. |
| `http_req_failed`: fracción de intentos fallidos. Una respuesta HTTP `200` satisface el check y cualquier otro estado HTTP se cuenta como fallo. | **< 1 %** durante la misma ventana. |

### Resultado de la ejecución local

Se ejecutó `k6 run --quiet -e BASE_URL=http://127.0.0.1:53295 perf/area_A.js` contra una instancia local aislada con una base temporal. k6 completó **120 intentos**, todos con HTTP `200`, sin iteraciones descartadas y con código de salida `0`.

| Indicador | Medición de k6 | SLO del piloto | Resultado |
|---|---:|---:|---|
| p95 de latencia | 28.08 ms | < 300 ms | Cumple |
| Errores | 0.00 % (0 de 120) | < 1 % | Cumple |

La medición verifica los dos umbrales para esta ejecución local, con una sola cuenta sintética y credenciales válidas. La aprobación del objetivo y la carga representativa quedan pendientes de negocio.

## Preguntas para negocio

1. **Carga.** ¿Validamos 10 navegaciones de API y 5 búsquedas por segundo en paralelo, más una navegación de navegador por segundo alternando catálogo y carrito? ¿Qué carga pico, mezcla de páginas, complejidad de búsqueda y tamaño de carrito necesitamos representar?
2. **Entorno, datos y ventana.** ¿Aceptamos 60 segundos de carga sostenida como ventana del piloto, con calentamiento separado y sin llegadas perdidas? ¿Qué entorno, tamaño de catálogo, estado de caché, navegador, dispositivo y red son representativos? ¿Qué ventana y tamaño de muestra exigirá la evaluación de producción?
3. **Fin de carga.** ¿Cuenta como cargado el catálogo cuando el contenido inicial y las imágenes del primer viewport están visibles y la página es utilizable? ¿En carrito basta el desglose visible o se exige que otros controles estén listos? ¿Hay que incluir casos vacíos y cargas con caché fría?
4. **Objetivo de página.** ¿Aceptamos que el 95 % de las navegaciones de cada página cumpla el umbral de 2 segundos y que los errores cuenten como incumplimientos? ¿Se requiere un objetivo más estricto para la cola de latencia?
5. **Objetivos de API.** ¿Aprobamos los p95 de 300 ms para listado, 250 ms para detalle y 400 ms para búsqueda? ¿Hacen falta presupuestos separados para distintos tamaños de catálogo o para la API del carrito?
6. **Errores.** ¿Aceptamos menos del 1 % global con la clasificación indicada? ¿Qué códigos esperados y qué timeout se aprueban por operación? ¿Hace falta un límite adicional por endpoint para detectar fallos concentrados?
7. **Login.** ¿Aprobamos p95 < 300 ms y errores < 1 % a 2 intentos/s durante 60 segundos? ¿Qué mezcla de cuentas, credenciales válidas e inválidas y carga simultánea debe representar una prueba de producción?
