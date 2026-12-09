---
name: revisar-pruebas
description: Revisa o audita pruebas automatizadas de QA Commerce Lab contra docs/requisitos.md. Úsala para detectar problemas en aserciones, expectativas, esperas, datos o mocks mediante una revisión de solo lectura.
---

# Revisar pruebas sin modificarlas

Lee las pruebas indicadas, las fixtures pertinentes y `docs/requisitos.md`. Usa `app/schemas.py` o el contrato OpenAPI disponible para contrastar la forma de las respuestas simuladas. Limítate al análisis estático y a la evidencia existente. No ejecutes pruebas ni modifiques archivos.

## Qué revisar

- **Aserciones débiles.** Señala comparaciones triviales o comprobaciones que pasarían aunque se incumpliera el requisito. Explica qué fallo quedaría sin detectar.
- **Resultados esperados copiados de la respuesta actual.** Busca valores derivados de la misma salida evaluada o fijados a partir de observaciones sin respaldo documental. Distingue la ausencia de respaldo de una copia demostrada. Si el comportamiento no está definido, indica «ambiguo».
- **Esperas fijas.** Identifica pausas usadas para sincronizar la prueba. Sugiere esperar el estado, evento o respuesta que la prueba necesita.
- **Datos reales.** Señala datos personales, credenciales o registros de producción respaldados por evidencia. Distingue los datos sintéticos del proyecto y describe el hallazgo sin reproducir valores sensibles.
- **Mocks que reemplazan lo que se prueba.** Identifica si el doble sustituye la regla, la interfaz o el comportamiento que debería verificar la prueba. Cuando se simule una dependencia, comprueba que la aserción observe el resultado y que la respuesta simulada respete el contrato.

## Informe

Usa esta tabla y cita el identificador del requisito cuando exista. Asigna la severidad según el impacto del fallo que podría pasar inadvertido o de los datos que podrían quedar expuestos.

| Prueba | Línea | Problema | Severidad | Requisito | Corrección |
|---|---|---|---|---|---|

Incluye únicamente hallazgos sustentados. Si una prueba está bien, omítela. Si no hay hallazgos, indícalo sin añadir filas de relleno. Describe las correcciones sin aplicarlas.
