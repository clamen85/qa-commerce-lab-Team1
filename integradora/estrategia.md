# Estrategia QA — Área A: Cuentas y sesión

**Sistema:** QA Commerce Lab · **Requisitos:** HU-01, HU-02, RN-01–RN-04, RNF-03, RNF-06\
**Base documental:** `Requisitos_qa_commerce_lab(4).pdf` (v1.0), `plantilla_prompts_qa(4).pdf` (P1, P4, P5) y `Lab_2_2_bdd_area_equipo.pdf`.\
**Estado:** Borrador para revisión del equipo; supuestos no aprobados.

## 1. Alcance y análisis P1

El área cubre registro de cliente (HU-01), inicio de sesión (HU-02), unicidad de correo (RN-01), contraseña de 8 a 64 caracteres con al menos una letra y un número (RN-02), mayoría de edad de 18 años cumplidos (RN-03), bloqueo por cinco fallos consecutivos durante 15 minutos (RN-04), almacenamiento mediante hash seguro y HTTPS (RNF-03), y etiquetas asociadas y uso por teclado (RNF-06). Las reglas aplican a web, app móvil y API REST cuando corresponda.

### 1.1 Reglas verificables

| ID | Referencia | Regla verificable |
|---|---|---|
| R01 | CA-01.1 | Registro solicita nombre, correo, contraseña, confirmación y fecha de nacimiento. |
| R02 | CA-01.2 | Todos los campos son obligatorios. |
| R03 | CA-01.3, RN-01 | Correo válido y no registrado previamente. |
| R04 | CA-01.4, RN-02 | Contraseña de 8–64 caracteres, al menos una letra y un número. |
| R05 | CA-01.4 | Confirmación coincide con contraseña. |
| R06 | CA-01.5, RN-03 | Edad mínima de 18 años cumplidos al registro. |
| R07 | CA-01.6 | Registro exitoso autentica y muestra `Bienvenido, {nombre}` en página principal. |
| R08 | CA-01.7 | Error junto a cada campo inválido; se conservan datos salvo contraseñas. |
| R09 | CA-02.1 | Credenciales correctas autentican y muestran página principal. |
| R10 | CA-02.2 | Credenciales incorrectas muestran `Correo o contraseña incorrectos`. |
| R11 | CA-02.3, RN-04 | Cinco fallos consecutivos bloquean cuenta 15 minutos. |
| R12 | CA-02.4 | Durante bloqueo, incluso con clave correcta, se muestra `Cuenta bloqueada temporalmente. Intenta más tarde.` |
| R13 | CA-02.5 | Sesión expira tras 30 minutos de inactividad. |
| R14 | RNF-03 | Contraseñas almacenadas con algoritmo de hash seguro. |
| R15 | RNF-03 | Toda comunicación usa HTTPS. |
| R16 | RNF-06 | Campos de formulario tienen etiquetas asociadas. |
| R17 | RNF-06 | Formularios pueden completarse solo con teclado. |

### 1.2 Entradas y salidas

| Flujo | Entradas / condiciones | Salidas documentadas |
|---|---|---|
| Registro | Nombre, correo, contraseña, confirmación, fecha de nacimiento | Cuenta creada y sesión autenticada con saludo si todos los datos cumplen; errores junto a campos inválidos y retención de datos no sensibles si no. |
| Inicio de sesión | Correo y contraseña | Autenticación y página principal si correctos; mensaje genérico si incorrectos. |
| Bloqueo | Cinco fallos consecutivos | Bloqueo de 15 minutos; mensaje de cuenta bloqueada incluso con contraseña correcta. |
| Inactividad | 30 minutos sin actividad | Expiración de sesión. |
| Seguridad | Contraseña y tráfico de red | Hash seguro en almacenamiento y HTTPS en comunicación. |
| Accesibilidad | Formularios de registro e inicio | Etiquetas asociadas y operación solo por teclado. |

## 2. Riesgos principales

*Impacto y probabilidad son estimaciones de QA, no datos del documento.*

| # | Riesgo | Requisito | Impacto | Probabilidad | Prueba |
|---|---|---|---|---|---|
| 1 | Correos duplicados generan múltiples cuentas | RN-01 | Alto | Media | Funcional/API/concurrencia |
| 2 | Se aceptan contraseñas fuera de política | RN-02 | Alto | Media | Límites/seguridad |
| 3 | Se registra un menor de edad | RN-03 | Alto | Media | Límites |
| 4 | No se bloquea al quinto fallo consecutivo | RN-04 | Alto | Alta | Seguridad/API |
| 5 | Se permite acceso durante bloqueo | CA-02.4 | Alto | Media | Seguridad |
| 6 | Sesión no expira tras 30 minutos inactivos | CA-02.5 | Alto | Media | Sesiones |
| 7 | Contraseñas sin hash seguro o tráfico sin HTTPS | RNF-03 | Alto | Media | Seguridad |
| 8 | Registro con campos ausentes o confirmación distinta | CA-01.2/01.4 | Alto | Media | Funcional |
| 9 | Mensaje revela qué credencial falló | CA-02.2 | Alto | Media | Seguridad |
| 10 | Formulario inaccesible por teclado o sin etiquetas | RNF-06 | Medio | Media | Accesibilidad |

## 3. Preguntas para negocio y supuestos temporales

**[AMBIGUO]** significa que el documento no define ese detalle. **Los supuestos son hipótesis de trabajo, NO requisitos aprobados**; las pruebas dependientes deben quedar pendientes de confirmación.

| ID | Requisito | Ambigüedad / pregunta | Supuesto provisional propuesto |
|---|---|---|---|
| A01 | CA-01.1 | ¿Longitud y caracteres permitidos en nombre? | Aceptar letras, espacios y acentos; no imponer máximo adicional. |
| A02 | RN-01 | ¿Mayúsculas/minúsculas hacen único un correo? | Comparar ignorando mayúsculas. |
| A03 | CA-01.3 | ¿Se recortan espacios externos del correo? | Recortar antes de validar. |
| A04 | RN-02 | ¿Se permiten espacios, símbolos y Unicode en contraseñas? | Permitir símbolos si cumplen las reglas expresas; Unicode queda pendiente. |
| A05 | RN-03 | ¿Zona horaria para determinar edad? | Fecha de servidor en zona horaria definida por negocio en México. |
| A06 | RN-03 | ¿Cumpleaños de 29 de febrero en año no bisiesto? | Considerar 1 de marzo, sujeto a confirmación. |
| A07 | CA-01.7 | ¿Textos exactos de validación? | Mensajes descriptivos junto al campo sin exigir literal. |
| A08 | RN-04 | ¿Login exitoso reinicia contador de fallos? | Reiniciarlo al autenticarse correctamente. |
| A09 | RN-04 | ¿Contador se reinicia tras 15 minutos de bloqueo? | Reiniciarlo al finalizar bloqueo. |
| A10 | RN-04 | ¿Fallos web/móvil/API comparten contador? | Contador único por cuenta. |
| A11 | CA-02.5 | ¿Qué acciones reinician la inactividad? | Actividad autenticada válida del usuario. |
| A12 | CA-02.5 | ¿Qué pantalla/mensaje aparece al expirar? | Solicitar autenticación al intentar continuar; interfaz pendiente. |
| A13 | RNF-03 | ¿Algoritmo y parámetros de hash aceptados? | Proponer Argon2id, sujeto a aprobación de seguridad. |
| A14 | RNF-06 | ¿Norma y nivel de accesibilidad? | Evaluar provisionalmente contra WCAG 2.2 AA. |

**Ambigüedades adicionales surgidas en P4:** no está especificado cómo contabilizar intentos simultáneos, si se permiten sesiones simultáneas en varios dispositivos, ni los códigos HTTP al usar sesión expirada. Registrar como preguntas técnicas/negocio antes de fijar oráculos.

## 4. Inventario de casos negativos y edge cases (P4)

### 4.1 Negativos de registro

| ID | Caso / dato | Referencia | Resultado esperado |
|---|---|---|---|
| N01 | Todos los campos vacíos | CA-01.2 | Errores junto a campos; no registro. |
| N02 | Correo `usuario-sin-arroba` | CA-01.3 | Error de correo; no registro. |
| N03 | Correo ya registrado | RN-01 | No se crea segunda cuenta. |
| N04 | Contraseña `Abc1234` (7) | RN-02 | Rechazo. |
| N05 | Contraseña de 65 caracteres | RN-02 | Rechazo. |
| N06 | Contraseña `abcdefgh` | RN-02 | Rechazo por no tener número. |
| N07 | Contraseña `12345678` | RN-02 | Rechazo por no tener letra. |
| N08 | Confirmación diferente | CA-01.4 | Error en confirmación; no registro. |
| N09 | Edad 17 años | RN-03 | Rechazo. |
| N10 | Fecha de nacimiento futura | RN-03 | No cumple 18 años; rechazo. |
| N11 | Error tras llenar formulario | CA-01.7 | Se conservan datos salvo contraseñas. |

### 4.2 Negativos de inicio de sesión

| ID | Caso | Referencia | Resultado esperado |
|---|---|---|---|
| N12 | Contraseña incorrecta | CA-02.2 | Mensaje genérico. |
| N13 | Correo inexistente | CA-02.2 | Mismo mensaje genérico. |
| N14 | Quinto fallo consecutivo | RN-04 | Bloqueo 15 minutos. |
| N15 | Contraseña correcta durante bloqueo | CA-02.4 | Sin acceso; mensaje de bloqueo. |
| N16 | Inactividad de 30 minutos | CA-02.5 | Sesión expirada. |
| N17 | Uso de sesión ya expirada | CA-02.5 | Sesión no vuelve a ser válida; código/respuesta específica [AMBIGUO]. |

### 4.3 Valores límite

| ID | Variable | Valor | Referencia | Resultado |
|---|---|---|---|---|
| E01 | Longitud de contraseña | 7 | RN-02 | Inválida |
| E02 | Longitud de contraseña | 8 con letra y número | RN-02 | Válida |
| E03 | Longitud de contraseña | 64 con letra y número | RN-02 | Válida |
| E04 | Longitud de contraseña | 65 | RN-02 | Inválida |
| E05 | Edad cumplida | 17 | RN-03 | Rechazo |
| E06 | Edad cumplida | 18 | RN-03 | Válida |
| E07 | Edad cumplida | 19 | RN-03 | Válida |
| E08 | Fallos consecutivos | 4 | RN-04 | Todavía no se alcanza bloqueo |
| E09 | Fallos consecutivos | 5 | RN-04 | Bloqueo |
| E10 | Tiempo desde bloqueo | 14 min 59 s | RN-04 | Sigue bloqueada |
| E11 | Tiempo desde bloqueo | 15 min | RN-04 | Termina bloqueo temporal |
| E12 | Inactividad | 29 min 59 s | CA-02.5 | Aún no se alcanza expiración |
| E13 | Inactividad | 30 min | CA-02.5 | Sesión expira |

### 4.4 Casos extremos adicionales

| ID | Caso | Referencia | Resultado / estado |
|---|---|---|---|
| E14 | Dos registros simultáneos con mismo correo | RN-01 | Solo una cuenta con ese correo. |
| E15 | Reenvío/doble envío del registro | RN-01 | No crear dos cuentas con mismo correo. |
| E16 | Correo con distinta capitalización | RN-01 | [AMBIGUO] normalización. |
| E17 | Correo con espacios externos | CA-01.3 | [AMBIGUO] recorte o rechazo. |
| E18 | Contraseña con espacios/Unicode | RN-02 | [AMBIGUO] caracteres y longitud. |
| E19 | Cumpleaños 29 de febrero | RN-03 | [AMBIGUO] regla calendario. |
| E20 | Login correcto tras cuatro fallos | RN-04 | Autenticación si no bloqueada; reinicio de contador [AMBIGUO]. |
| E21 | Fallos repartidos entre web y móvil | RN-04 | Bloqueo por cinco consecutivos; agregación entre canales [AMBIGUO]. |
| E22 | Intentos simultáneos | RN-04 | [AMBIGUO] contabilización concurrente. |
| E23 | Actividad justo antes de 30 minutos | CA-02.5 | [AMBIGUO] qué reinicia temporizador. |
| E24 | Dos sesiones en distintos dispositivos | HU-02 | [AMBIGUO] simultaneidad de sesiones. |

### 4.5 Seguridad y accesibilidad

| ID | Caso | Referencia | Resultado esperado |
|---|---|---|---|
| S01 | Contraseña guardada en texto plano | RNF-03 | Incumplimiento: debe almacenarse con hash seguro. |
| S02 | Tráfico de autenticación por HTTP | RNF-03 | Incumplimiento: toda comunicación debe usar HTTPS. |
| S03 | Campo sin etiqueta asociada | RNF-06 | Incumplimiento. |
| S04 | Campo inaccesible con teclado | RNF-06 | Incumplimiento. |
| S05 | No se puede enviar formulario con teclado | RNF-06 | Incumplimiento. |

**Total inventariado:** 17 negativos + 24 edge cases + 5 de seguridad/accesibilidad = 46 entradas, con solapamientos deliberados.

## 5. Escenarios BDD — P5 (Gherkin en español)

Se incluyen **19 escenarios/esquemas**. Los esquemas generan más de una ejecución por sus filas de ejemplos. Las precondiciones sobre datos no documentados son datos de prueba, no reglas nuevas.

```gherkin
# language: es

Característica: HU-01 Registro de cliente
  Como visitante
  Quiero crear una cuenta
  Para poder comprar en la tienda

  @HU-01 @CA-01.6
  Escenario: Registro exitoso
    Dado que soy un visitante
    Y capturo los cinco campos obligatorios
    Y el correo "ana@example.com" no está registrado
    Y uso la contraseña "Clave1234" y confirmación idéntica
    Y tengo 20 años cumplidos
    Cuando solicito el registro con nombre "Ana"
    Entonces se crea la cuenta
    Y quedo autenticado
    Y veo la página principal
    Y se muestra "Bienvenido, Ana"

  @HU-01 @CA-01.2
  Escenario: Campos obligatorios vacíos
    Dado que soy visitante
    Y todos los campos de registro están vacíos
    Cuando solicito el registro
    Entonces se muestra un error junto a cada campo obligatorio
    Y no se completa el registro

  @HU-01 @RN-01 @CA-01.3
  Escenario: Correo ya registrado
    Dado que existe una cuenta con correo "ana@example.com"
    Cuando intento registrar otra cuenta con ese correo
    Entonces se muestra un error junto al correo
    Y no se crea otra cuenta con ese correo

  @HU-01 @CA-01.3
  Escenario: Correo con formato inválido
    Dado que soy visitante
    Y capturo "correo-invalido" como correo
    Y los demás datos son válidos
    Cuando solicito el registro
    Entonces se muestra un error junto al correo
    Y no se completa el registro

  @HU-01 @RN-02 @CA-01.4
  Esquema del escenario: Política de contraseña
    Dado que soy visitante
    Y proporciono la contraseña "<clave>"
    Y la confirmación coincide
    Y los demás datos son válidos
    Cuando solicito el registro
    Entonces la contraseña se considera "<resultado>"

    Ejemplos:
      | clave    | resultado |
      | Abc1234  | inválida  |
      | Abc12345 | válida    |
      | Abcdefgh | inválida  |
      | 12345678 | inválida  |

  @HU-01 @CA-01.4
  Escenario: Confirmación distinta
    Dado que soy visitante
    Y capturo la contraseña "Clave1234"
    Y confirmo "Clave5678"
    Y los demás datos son válidos
    Cuando solicito el registro
    Entonces se muestra un error junto a la confirmación
    Y no se completa el registro

  @HU-01 @RN-03 @CA-01.5
  Esquema del escenario: Mayoría de edad
    Dado que soy visitante
    Y tengo <edad> años cumplidos a la fecha de registro
    Y los demás datos son válidos
    Cuando solicito el registro
    Entonces la edad se considera "<resultado>"

    Ejemplos:
      | edad | resultado |
      | 17   | inválida  |
      | 18   | válida    |
      | 19   | válida    |

  @HU-01 @CA-01.7
  Escenario: Conservación de datos ante error
    Dado que he capturado todos los datos de registro
    Y la confirmación de contraseña no coincide
    Cuando solicito el registro
    Entonces aparece un error junto a la confirmación
    Y se conservan los datos no correspondientes a contraseñas
    Y no se conservan los valores de contraseña ni confirmación

Característica: HU-02 Inicio de sesión
  Como cliente
  Quiero iniciar sesión con correo y contraseña
  Para acceder a mi cuenta

  @HU-02 @CA-02.1
  Escenario: Inicio correcto
    Dado que existe un cliente registrado no bloqueado
    Cuando inicia sesión con correo y contraseña correctos
    Entonces queda autenticado
    Y ve la página principal

  @HU-02 @CA-02.2
  Escenario: Contraseña incorrecta
    Dado que existe un cliente registrado no bloqueado
    Cuando intenta entrar con contraseña incorrecta
    Entonces se muestra "Correo o contraseña incorrectos"
    Y no queda autenticado

  @HU-02 @CA-02.2
  Escenario: Correo inexistente
    Dado que el correo "desconocido@example.com" no está registrado
    Cuando se intenta iniciar sesión con ese correo
    Entonces se muestra "Correo o contraseña incorrectos"
    Y el mensaje no indica cuál credencial falló

  @HU-02 @RN-04 @CA-02.3
  Escenario: Quinto fallo consecutivo
    Dado que existe una cuenta no bloqueada
    Y acumula cuatro intentos fallidos consecutivos
    Cuando ocurre el quinto intento fallido consecutivo
    Entonces la cuenta queda bloqueada durante 15 minutos

  @HU-02 @CA-02.4
  Escenario: Contraseña correcta durante bloqueo
    Dado que una cuenta está bloqueada
    Y no han transcurrido los 15 minutos de bloqueo
    Cuando el cliente intenta entrar con la contraseña correcta
    Entonces se muestra "Cuenta bloqueada temporalmente. Intenta más tarde."
    Y no queda autenticado

  @HU-02 @RN-04
  Escenario: Fin del bloqueo temporal
    Dado que la cuenta fue bloqueada por cinco fallos consecutivos
    Cuando transcurren los 15 minutos de bloqueo
    Entonces termina el período de bloqueo temporal

  @HU-02 @CA-02.5
  Escenario: Expiración por inactividad
    Dado que un cliente tiene una sesión autenticada
    Cuando acumula 30 minutos de inactividad
    Entonces la sesión expira

Característica: RNF-03 Seguridad

  @RNF-03
  Escenario: Contraseña almacenada con hash seguro
    Dado que un visitante proporciona una contraseña válida
    Cuando se registra correctamente
    Entonces la contraseña se almacena usando un algoritmo de hash seguro

  @RNF-03
  Escenario: Comunicación mediante HTTPS
    Dado que un usuario utiliza registro o inicio de sesión
    Cuando intercambia información con el sistema
    Entonces toda la comunicación usa HTTPS

Característica: RNF-06 Accesibilidad

  @RNF-06
  Escenario: Etiquetas de campos asociadas
    Dado que un usuario accede al registro o al inicio de sesión
    Cuando se presentan los campos
    Entonces cada campo tiene una etiqueta asociada

  @RNF-06
  Escenario: Formulario operable solo con teclado
    Dado que un usuario accede al registro o al inicio de sesión
    Cuando utiliza únicamente el teclado
    Entonces puede completar todos los campos
    Y puede enviar el formulario sin usar mouse
```

### 5.1 Matriz de cobertura

| Requisito | Cobertura BDD | Pendientes |
|---|---|---|
| HU-01 | Registro, campos vacíos, correo, contraseña, edad, errores | Ampliar 64/65 caracteres, concurrencia |
| HU-02 | Login correcto/incorrecto, bloqueo, expiración | Reglas de reinicio de contadores y actividad |
| RN-01 | Correo duplicado | Normalización y carrera |
| RN-02 | Composición y límite inferior | Límite superior 64/65 |
| RN-03 | 17/18/19 años | 29 de febrero y zona horaria |
| RN-04 | Cinco fallos, bloqueo, fin del período | Fallos concurrentes y multicanal |
| RNF-03 | Hash y HTTPS | Algoritmo/parámetros a acordar |
| RNF-06 | Etiquetas y teclado | Nivel de conformidad a acordar |

## 6. Auditoría y siguientes pasos

1. Revisar con negocio las preguntas A01–A14, priorizando A02, A08, A10, A11 y A13.
2. Completar los esquemas BDD con los límites de 64/65 caracteres y tiempos inmediatamente antes y en el umbral.
3. Verificar cada escenario en web, móvil y API donde aplique, sin añadir respuestas HTTP o detalles de interfaz no especificados.
4. Incorporar esta información a `estrategia.md`: alcance, riesgos, preguntas y escenarios BDD. La matriz de trazabilidad final se completa en la siguiente sesión, según el laboratorio.

**Criterio de revisión:** un escenario no se considera validado solo por existir en este documento. Debe comprobarse que la referencia es real, el resultado observable es verificable y las ambigüedades no se han convertido silenciosamente en reglas.
