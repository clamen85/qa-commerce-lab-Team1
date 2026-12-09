# Reporte de rendimiento · Equipo 1

## 1. Resumen

- Listado y detalle cumplen sus SLO de p95. Búsqueda registra **558.75 ms** frente a un límite de **400 ms**, un exceso de **158.75 ms**. [Resumen de k6](resultados/resumen.json), [SLO](slo.md#sli-y-slo-por-endpoint)
- La tasa global de errores del catálogo fue **0 de 1,502**. En una corrida separada, el login del Área A cumplió sus dos umbrales con p95 de **28.08 ms** y **0 de 120** errores. [Resumen de k6](resultados/resumen.json), [ejecución del login](slo.md#resultado-de-la-ejecución-local)
- En la segunda medición, `a` fue el único término sin `sort` cuyas cinco muestras superaron **400 ms**. Su mediana bajó de **545.41 ms** a **7.88 ms** al solicitar `sort=price_asc`. [Muestras de curl](busqueda_comparativa.csv)

## 2. Qué se probó

- **Carga del catálogo.** [catalogo.js](catalogo.js) programa **10 navegaciones/s** (un listado y un detalle por navegación) y **5 búsquedas/s** durante **60 s**. El resumen registra **901 iteraciones** y **1,502 solicitudes**. La fecha de modificación del resumen es **2026-12-08, 23:37:55 UTC−06:00**. El resumen no guarda la revisión del servidor que lo generó. [Resumen de k6](resultados/resumen.json)
- **Comparación de búsqueda.** El **2026-12-08** se midió en `localhost:8000` una solicitud de `search=a` con y sin `sort=price_asc`. Después se midieron los cinco términos de `catalogo.js`, con **5 repeticiones por término y variante** y orden alternado entre rondas. Se registraron **50 respuestas HTTP 200**. Las consultas de control al JSON confirmaron el mismo `total` con y sin orden para los cinco términos. El `HEAD` del workspace al revisar el código era `7eb8e72`. [Muestras de curl](busqueda_comparativa.csv)
- **Login del Área A.** La [prueba de login](area_A.js) corrió por separado, en una instancia local aislada con base temporal, a **2 solicitudes/s durante 60 s**. Usó una cuenta válida del seed y completó **120 solicitudes** sin descartar iteraciones. [Ejecución del login](slo.md#resultado-de-la-ejecución-local)

## 3. Resultados

Latencias en milisegundos. Los percentiles de listado, detalle y búsqueda se calculan sobre respuestas HTTP `200`. Las cifras del login proceden de la salida de terminal de su corrida independiente.

| Endpoint | Solicitudes | Mediana | p95 | p99 | Máximo | Errores | SLO | ¿Cumple? |
|---|---:|---:|---:|---:|---:|---|---|---|
| `GET /api/products` · listado | 601 | 8.76 | 21.33 | 31.51 | 38.47 | 0 de 601 checks fallidos | p95 < 300 ms | Sí |
| `GET /api/products/{id}` · detalle | 601 | 6.83 | 12.35 | 20.48 | 31.42 | 0 de 601 checks fallidos | p95 < 250 ms | Sí |
| `GET /api/products?search=…` · búsqueda | 300 | 39.03 | 558.75 | 571.04 | 598.67 | 0 de 300 checks fallidos | p95 < 400 ms | **No** |
| **Global del catálogo** | **1,502** | **8.46** | **58.81** | **558.62** | **598.67** | **0.00 %** (`http_req_failed`) | Errores < 1 % | **Sí, en errores** |
| `POST /api/auth/login` · Área A | 120 | 24.52 | 28.08 | 45.96 | 65.60 | 0.00 % (0 de 120) | p95 < 300 ms y errores < 1 % | Sí |

Fuentes: [resumen del catálogo](resultados/resumen.json), [umbrales propuestos](slo.md) y [ejecución del login](slo.md#resultado-de-la-ejecución-local). Los conteos por operación vienen de los checks de k6. El check de detalle acepta `200` o `404` y los percentiles de esa fila solo incluyen `200`.

## 4. Hallazgos

- En la primera carga, la búsqueda pasó de **39.03 ms** de mediana a **554.59 ms** en p90. El p95 global fue **58.81 ms**, por lo que el agregado ocultó el incumplimiento de esa operación. El p99 global de espera al primer byte y el de la duración total fueron **558.62 ms** al redondear a dos decimales. [Resumen de k6](resultados/resumen.json)
- La primera comparación con `curl` para `a` dio **549.62 ms** sin `sort` y **7.34 ms** con `sort=price_asc`. En las cinco repeticiones, `a` sin orden quedó entre **543.43 y 546.78 ms**. Ninguna muestra de los otros términos superó **60.57 ms**. El mayor tiempo observado con `price_asc` fue **29.29 ms**. [Muestras de curl](busqueda_comparativa.csv)

| Término | Coincidencias (`total` en JSON) | Mediana sin `sort` | Mediana con `price_asc` |
|---|---:|---:|---:|
| `a` | 34 | 545.41 ms | 7.88 ms |
| `audio` | 0 | 6.51 ms | 6.97 ms |
| `teclado` | 1 | 22.65 ms | 6.90 ms |
| `mouse` | 2 | 55.53 ms | 6.13 ms |
| `smart` | 3 | 54.42 ms | 7.68 ms |

Las medianas usan `curl.exe -sS -o NUL -w '%{http_code},%{time_total},%{time_starttransfer}'` con la misma URL y filtro, añadiendo únicamente `&sort=price_asc` en la variante ordenada. Los conteos vienen de una consulta JSON adicional por variante y término. [CSV de las 50 mediciones](busqueda_comparativa.csv)

## 5. Causa probable

La hipótesis era que la cola lenta se concentraba en búsquedas amplias sin orden explícito. El código confirma un mecanismo concreto. Cuando hay `search` y falta `sort`, la ruta calcula relevancia para **cada coincidencia**. Para ello hace una consulta de popularidad y una espera simulada de **15 ms** por producto, antes de tomar la página de **20 productos**. Para `a`, las **34 coincidencias** implican **510 ms** de espera nominal, del mismo orden que la mediana de **545.41 ms**. Con `price_asc`, el orden se resuelve en SQL y se omite el cálculo de relevancia. [Cálculo por producto](../app/routes/products.py#L25), [selección del orden](../app/routes/products.py#L57), [relevancia y paginación](../app/routes/products.py#L65)

## 6. Recomendaciones

1. Optimizar el cálculo de relevancia antes de cambiar el orden que ve el usuario. Evaluar una consulta agregada o un cálculo previo que evite la consulta y la espera por producto. Usar los casos de **0, 1, 2, 3 y 34 coincidencias** para verificar que el orden, el total y la paginación se conserven. [Comportamiento de la ruta](../app/routes/products.py#L57), [mediciones](busqueda_comparativa.csv)
2. Repetir el piloto con **10 navegaciones/s y 5 búsquedas/s durante 60 s**, etiquetando por término y variante. Comprobar **p95 < 400 ms** para búsqueda, **< 1 %** de errores y ausencia de llegadas descartadas. Reportar también p99 por término para detectar si persiste la cola. [Script](catalogo.js), [SLO](slo.md#sli-y-slo-por-endpoint)

## 7. Limitaciones

- Las corridas de carga duran **60 s** y las comparaciones de curl tienen **5 muestras por combinación**, ejecutadas en serie. La comparación aísla el orden, pero no demuestra que la variante ordenada cumpla bajo la carga simultánea de k6. [Script](catalogo.js), [muestras](busqueda_comparativa.csv)
- Se midieron respuestas HTTP, no la carga completa de catálogo o carrito en navegador que pide RNF-01. El login local con **120 intentos** de una cuenta válida tampoco representa la mezcla de autenticación de producción. [RNF-01](../docs/requisitos.md#L229), [ejecución del login](slo.md#resultado-de-la-ejecución-local)

## 8. Uso de IA

Se pidió a Codex que analizara el resumen sin leer la aplicación. Indicó que la cola lenta se concentraba en búsqueda y planteó procesamiento o cola antes del primer byte. El dato inicial era un **p99 de espera de 558.62 ms**, prácticamente igual al p99 total. Después se comprobaron **50 solicitudes** con curl y se revisó la ruta. La explicación pasó de una hipótesis general de espera a un mecanismo comprobable: la relevancia por coincidencia sin `sort`, con **34 × 15 ms = 510 ms** de espera nominal para `a`. Las mediciones no sostienen una causa general de red ni prueban un cuello de botella de base de datos. [Resumen inicial](resultados/resumen.json), [muestras](busqueda_comparativa.csv), [ruta](../app/routes/products.py#L25)
