# Política de uso de IA en QA — Equipo 1

Área A, Cuentas y sesión · Propuesta para revisión del equipo

## La IA puede hacerlo sin revisión previa

- La IA puede resumir requisitos del laboratorio, ordenar ideas y generar ejemplos sintéticos en modo de solo lectura. Quien hizo la solicitud coteja el resultado con la fuente antes de usarlo.

## La IA puede proponerlo, pero requiere revisión humana antes de aceptarlo

- Antes de integrar pruebas, clasificaciones o reportes de defectos, otra persona revisa el diff y la evidencia. Comprueba el resultado esperado contra la HU, el CA o la RN y verifica el contrato OpenAPI cuando corresponda.
- En negativos, quien revisa comprueba el rechazo y el estado posterior que exige el requisito. Para mocks, coteja campos obligatorios y opcionales con OpenAPI y con el alcance del ejercicio. El comentario de revisión identifica las comprobaciones.

## La IA nunca debe hacerlo

- La IA nunca debilita aserciones, oculta fallas ni modifica `app/` o `mobile/`. El revisor bloquea cambios que infrinjan `AGENTS.md`. Ante un defecto confirmado, conserva la aserción y exige un reporte con evidencia y un `xfail` estricto vinculado al defecto.

## Datos que nunca se comparten con herramientas de IA

- Quien prepara un prompt o adjunto excluye datos personales reales, contraseñas, tokens, claves y material confidencial de clientes o proyectos. Antes de enviarlo, inspecciona capturas y logs, elimina secretos y sustituye datos personales por valores sintéticos de `data/generador.py` y `example.com`.

## Cómo verificamos el trabajo de la IA

- **Bitácora 1.** Antes de correr pytest, quien ejecuta confirma la raíz, el intérprete de `.venv` y las dependencias. Guarda comando y salida con la cantidad de pruebas recopiladas. Cero pruebas invalida la ejecución.
- **Bitácora 2.** Antes de afirmar reproducibilidad, quien ejecuta compara las salidas de dos corridas con la misma semilla y verifica que la prueba compruebe esa propiedad. Guarda la semilla y el resultado de la comparación.
- **Bitácora 3.** Antes de atribuir una causa de latencia, quien analiza repite la medición variando un factor y contrasta el resultado con la implementación. Adjunta las muestras y documenta la conclusión en la bitácora.

## Métricas para saber si nos está ayudando

- Por iteración, el equipo registra en la bitácora modalidad, minutos y resultado de la primera revisión. Compara casos con IA frente a una línea base sin IA del mismo tipo y complejidad, con los mismos criterios de aceptación.
- **Tiempo:** minutos totales de preparación, revisión y corrección, incluidos los casos descartados, divididos entre los casos aprobados.
- **Retrabajo:** porcentaje de casos revisados que requirieron corregir el resultado esperado, los datos, los pasos o la aserción.
- **Trazabilidad y evidencia:** porcentaje de casos revisados cuya primera entrega cita el requisito y adjunta el resultado de ejecución.
