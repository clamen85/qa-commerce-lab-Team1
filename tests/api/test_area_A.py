"""Pruebas de contrato y reglas de negocio del área Cuentas."""

from datetime import date

import pytest

from tests.api.contrato import validar


REGISTRO_VALIDO = {
    "name": "Cliente de prueba API",
    "email": "registro.area.a@example.com",
    "password": "Prueba12",
    "password_confirm": "Prueba12",
    "birth_date": "1990-05-15",
}


def test_registro_crea_cuenta_y_devuelve_una_sesion_activa(api, contrato):
    """CA-01.4, CA-01.6 y RN-02: registro válido con contraseña de 8 caracteres."""
    res = api.post("/api/auth/register", json=REGISTRO_VALIDO)

    assert res.status_code == 201
    datos = res.json()
    validar(contrato, "AuthOut", datos)
    assert datos["user"]["name"] == REGISTRO_VALIDO["name"]
    assert datos["user"]["email"] == REGISTRO_VALIDO["email"]

    perfil = api.get("/api/me", headers={"Authorization": f"Bearer {datos['token']}"})
    assert perfil.status_code == 200
    validar(contrato, "UserOut", perfil.json())
    assert perfil.json() == datos["user"]


@pytest.mark.parametrize(
    ("cambios", "campo"),
    [
        pytest.param({"email": "correo-invalido"}, "email", id="CA-01.3-correo-invalido"),
        pytest.param(
            {"password": "Prueb12", "password_confirm": "Prueb12"},
            "password",
            id="CA-01.4-RN-02-clave-de-7-caracteres",
        ),
        pytest.param(
            {"password_confirm": "OtraClave12"},
            "password_confirm",
            id="CA-01.4-confirmacion-distinta",
        ),
        pytest.param(
            {"birth_date": f"{date.today().year - 17}-01-01"},
            "birth_date",
            id="CA-01.5-RN-03-menor-de-edad",
        ),
    ],
)
def test_registro_devuelve_un_error_en_el_campo_invalido(api, contrato, cambios, campo):
    """CA-01.7: se informa qué campo incumple su criterio de aceptación."""
    res = api.post("/api/auth/register", json={**REGISTRO_VALIDO, **cambios})

    assert res.status_code == 400
    datos = res.json()
    validar(contrato, "ErrorOut", datos)
    assert set(datos["errors"]) == {campo}
    assert datos["errors"][campo].strip()


def test_registro_rechaza_un_correo_ya_registrado(api, contrato):
    """CA-01.3 y RN-01: cada correo se puede registrar una sola vez."""
    res = api.post(
        "/api/auth/register",
        json={**REGISTRO_VALIDO, "email": "ana.garcia@example.com"},
    )

    assert res.status_code == 409
    datos = res.json()
    validar(contrato, "ErrorOut", datos)
    assert datos["errors"] == {"email": "Este correo ya está registrado"}


def test_registro_rechaza_un_tipo_que_incumple_el_contrato(api, contrato):
    """OpenAPI, RegisterIn.name: el nombre debe ser una cadena."""
    res = api.post("/api/auth/register", json={**REGISTRO_VALIDO, "name": 123})

    assert res.status_code == 422
    datos = res.json()
    validar(contrato, "HTTPValidationError", datos)
    assert [error["loc"] for error in datos["detail"]] == [["body", "name"]]


def test_login_valido_devuelve_una_sesion_activa(api, contrato):
    """CA-02.1: las credenciales correctas autentican al cliente."""
    res = api.post(
        "/api/auth/login",
        json={"email": "ana.garcia@example.com", "password": "Password123"},
    )

    assert res.status_code == 200
    datos = res.json()
    validar(contrato, "AuthOut", datos)
    assert datos["user"]["email"] == "ana.garcia@example.com"

    perfil = api.get("/api/me", headers={"Authorization": f"Bearer {datos['token']}"})
    assert perfil.status_code == 200
    validar(contrato, "UserOut", perfil.json())
    assert perfil.json() == datos["user"]


def test_login_con_contrasena_incorrecta_devuelve_mensaje_generico(api, contrato):
    """CA-02.2: el mensaje no identifica qué credencial falló."""
    res = api.post(
        "/api/auth/login",
        json={"email": "ana.garcia@example.com", "password": "ClaveIncorrecta123"},
    )

    assert res.status_code == 401
    datos = res.json()
    validar(contrato, "ErrorOut", datos)
    assert datos["detail"] == "Correo o contraseña incorrectos"


def test_me_devuelve_el_perfil_del_cliente_autenticado(api_ana, contrato):
    """OpenAPI, GET /api/me: el perfil de la sesión cumple UserOut."""
    res = api_ana.get("/api/me")

    assert res.status_code == 200
    datos = res.json()
    validar(contrato, "UserOut", datos)
    assert datos["email"] == "ana.garcia@example.com"
    assert datos["name"] == "Ana García"


def test_me_sin_autorizacion_requiere_iniciar_sesion(api, contrato):
    """OpenAPI, GET /api/me: una petición sin sesión recibe 401 con ErrorOut."""
    res = api.get("/api/me")

    assert res.status_code == 401
    datos = res.json()
    validar(contrato, "ErrorOut", datos)
    assert datos["detail"] == "Debes iniciar sesión"
