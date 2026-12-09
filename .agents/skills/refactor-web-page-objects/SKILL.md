---
name: refactor-web-page-objects
description: Refactoriza suites web existentes de pytest y Playwright al patrón Page Object y verifica la equivalencia entre la suite original y la refactorizada.
---

# Refactorizar pruebas web a Page Objects

1. **Establece la línea base.** Pide la línea base de la suite original (comando, entorno y resultados). Si no está disponible y puedes ejecutar las pruebas, ejecútalas antes de editar y registra los casos, los resultados y los fallos preexistentes. Usa la configuración del repositorio y los fixtures actuales.
2. **Conserva todas las comprobaciones.** Antes de refactorizar, inventaría cada aserción por escenario, incluso las de los helpers que intervienen. Documenta su equivalente en la nueva suite y comprueba que verifica el mismo elemento, valor esperado y condición, con la misma precisión. Conserva los datos, las precondiciones, la parametrización y los casos negativos.
3. **Extrae Page Objects.** Reutiliza el fixture `page` y las convenciones del repositorio. Pon en cada objeto los localizadores y las acciones sobre su página o componente. Deja las expectativas del escenario visibles en la prueba y usa `expect` de Playwright. Prefiere `get_by_role` con nombre accesible y `get_by_label`. Usa un identificador de prueba estable ya existente cuando no haya un localizador accesible adecuado. Evita selectores dependientes de la estructura HTML y esperas fijas como `time.sleep` o `page.wait_for_timeout`. Sincroniza con el estado observable que requiere el siguiente paso.
4. **Verifica ambas suites.** Mantén intactas la aplicación, los fixtures y la suite original. Ejecuta la original y la refactorizada con la misma configuración y condiciones de aislamiento después de la refactorización. Presenta los comandos, sus resultados y la correspondencia de todas las aserciones. Si una ejecución falta, hay diferencias sin explicar o quedan comprobaciones sin equivalente, registra el pendiente. Propón retirar la suite original solo después de verificar ambas ejecuciones y confirmar la equivalencia. Su retiro requiere una solicitud aparte.
