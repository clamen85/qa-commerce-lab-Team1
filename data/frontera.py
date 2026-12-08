"""Datos de frontera e inválidos derivados de las reglas de negocio (Lab 3.2).

Cada función devuelve una lista de casos (valor, es_valido, descripción) para usar en
pruebas parametrizadas. Los casos salen del DOCUMENTO DE REQUISITOS, no del código de la app.

La primera función es el ejemplo. Las siguientes cubren el área A (Cuentas y sesión).
"""


def contrasenas() -> list[tuple[str, bool, str]]:
    """Ejemplo · RN-02: entre 8 y 64 caracteres, con al menos una letra y un número."""
    return [
        ("abc1234", False, "7 caracteres (debajo del mínimo)"),
        ("abcd1234", True, "8 caracteres (mínimo)"),
        ("a1" * 32, True, "64 caracteres (máximo)"),
        ("a1" * 32 + "b", False, "65 caracteres (arriba del máximo)"),
        ("abcdefgh", False, "solo letras"),
        ("12345678", False, "solo números"),
        ("", False, "vacía"),
    ]


def fechas_nacimiento() -> list[tuple[str | int | float, bool, str]]:
    """RN-03 y CA-01.1–2: registrar con fecha de referencia 2026-11-18."""
    return [
        ("2008-11-17", True, "cumplió 18 años ayer"),
        ("2008-11-18", True, "cumple 18 años hoy"),
        ("2008-11-19", False, "cumple 18 años mañana"),
        ("2008-02-30", False, "fecha de calendario inexistente"),
        ("ayer", False, "texto sin una fecha verificable"),
        (20081118, False, "entero en lugar de una fecha"),
        (2008.11, False, "decimal en lugar de una fecha"),
        ("", False, "fecha obligatoria vacía"),
    ]


def intentos_fallidos() -> list[tuple[int, bool, str]]:
    """RN-04: enviar N intentos con clave errónea y luego una con clave correcta.

    El booleano indica si se admite el acceso con la clave correcta antes de que
    transcurran 15 minutos desde el bloqueo. Cada caso parte de una cuenta sin fallos.
    """
    return [
        (4, True, "cuatro fallos consecutivos, cuenta aún habilitada"),
        (5, False, "el quinto fallo consecutivo activa el bloqueo"),
        (6, False, "el sexto intento ocurre durante el bloqueo"),
    ]


def segundos_desde_bloqueo() -> list[tuple[int, bool, str]]:
    """RN-04: probar el acceso con clave correcta tras N segundos de bloqueo."""
    return [
        (899, False, "14 min 59 s, bloqueo vigente"),
        (900, True, "15 min exactos, bloqueo terminado"),
        (901, True, "15 min 1 s, bloqueo terminado"),
    ]
