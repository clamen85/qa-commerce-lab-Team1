"""Lab 6.1 · Pruebas negativas y de seguridad de la API.

Fixtures: api (sin sesión), api_ana (Ana García), api_luis (Luis Pérez).
Recuerden: la orden 1 pertenece a Luis Pérez (datos base).

Ideas (OWASP API Top 10 2023):
  - API1 BOLA: ¿Ana puede ver, pagar o cancelar una orden de Luis cambiando el ID?
  - API2 Autenticación: token inválido, sin token, mensajes de error del login
  - Mensajes de error: ¿revelan datos personales? (RNF-04, CWE-209)
  - Entradas inválidas: tipos incorrectos, campos faltantes, valores fuera de rango
"""

from datetime import date, timedelta

import pytest


def test_token_invalido(api):  # ejemplo · HU-06, CA-06.4
    api.session.headers["Authorization"] = "Bearer token-inventado"
    res = api.get("/api/cart")
    assert res.status_code == 401
    assert res.json()["detail"].strip()


@pytest.mark.xfail(
    strict=True,
    reason="BUG-xx: Ana recibe HTTP 200 al consultar la orden de Luis (CA-12.5)",
)
def test_ana_no_puede_ver_la_orden_de_luis(api_ana, api_luis):
    # CA-12.2, CA-12.5: Luis puede consultar su orden y Ana no puede verla.
    ruta = "/api/orders/1"
    propia = api_luis.get(ruta)
    assert propia.status_code == 200
    assert propia.json()["id"] == 1

    ajena = api_ana.get(ruta)
    assert 400 <= ajena.status_code < 500
    error = ajena.json()
    assert error["detail"].strip()
    assert {"address", "items", "total", "status"}.isdisjoint(error)


def test_login_devuelve_el_mismo_mensaje_con_credenciales_incorrectas(api):
    # CA-02.2: el mensaje de error no distingue entre correo y contraseña incorrectos.
    # CA-02.1: las credenciales correctas autentican al cliente.
    ruta = "/api/auth/login"
    correo_registrado = "ana.garcia@example.com"
    for correo in (correo_registrado, "sin-registro@example.com"):
        respuesta = api.post(ruta, json={"email": correo, "password": "Incorrecta123"})
        assert respuesta.status_code == 401
        assert respuesta.json()["detail"] == "Correo o contraseña incorrectos"

    correcta = api.post(ruta, json={"email": correo_registrado, "password": "Password123"})
    assert correcta.status_code == 200
    assert correcta.json()["token"]


def test_pago_rechazado_no_expone_datos_de_tarjeta(api_ana):
    # CA-11.5, §4.3, RNF-04: el rechazo por fondos insuficientes usa el mensaje
    # genérico y omite los datos de la tarjeta en los detalles del error.
    carrito = api_ana.post("/api/cart/items", json={"product_id": 4, "quantity": 1})
    assert carrito.status_code == 200
    direccion = {
        "street": "Calle Falsa 123",
        "neighborhood": "Centro",
        "city": "Monterrey",
        "state": "Nuevo León",
        "postal_code": "64000",
        "phone": "8100000000",
    }
    orden = api_ana.post("/api/orders", json={"address": direccion})
    assert orden.status_code == 201
    assert orden.json()["status"] == "Pendiente de pago"
    orden_id = orden.json()["id"]

    tarjeta = {
        "card_holder": "Titular de Prueba",
        "card_number": "4000 0000 0000 0002",
        "expiry": f"12/{(date.today().year + 1) % 100:02d}",
        "cvv": "739",
    }
    rechazo = api_ana.post(f"/api/orders/{orden_id}/pay", json=tarjeta)
    assert 400 <= rechazo.status_code < 500
    assert rechazo.json()["detail"] == "Pago rechazado. Verifica tus datos o usa otra tarjeta."
    for dato in (*tarjeta.values(), tarjeta["card_number"].replace(" ", "")):
        assert dato not in rechazo.text


def test_registro_sin_nombre(api):
    # CA-01.1, CA-01.2, CA-01.7: el nombre es obligatorio y se señala su omisión.
    datos = {
        "email": "registro-sin-nombre@example.com",
        "password": "Password123",
        "password_confirm": "Password123",
        "birth_date": "1990-01-01",
    }
    respuesta = api.post("/api/auth/register", json=datos)
    assert respuesta.status_code == 400
    assert respuesta.json()["errors"]["name"].strip()

    control = api.post("/api/auth/register", json={**datos, "name": "Cliente de Prueba"})
    assert control.status_code == 201


def test_carrito_rechaza_cantidad_superior_a_diez(api_ana):
    # CA-06.2, RN-05: el máximo es de diez unidades por producto.
    producto_id = 4
    producto = api_ana.get(f"/api/products/{producto_id}")
    assert producto.status_code == 200
    assert producto.json()["stock"] >= 11
    inicial = api_ana.get("/api/cart")
    assert inicial.status_code == 200
    assert inicial.json()["items"] == []

    ruta = "/api/cart/items"
    respuesta = api_ana.post(ruta, json={"product_id": producto_id, "quantity": 11})
    assert respuesta.status_code == 400
    assert respuesta.json()["detail"].strip()
    carrito = api_ana.get("/api/cart")
    assert carrito.status_code == 200
    assert carrito.json()["items"] == []

    control = api_ana.post(ruta, json={"product_id": producto_id, "quantity": 10})
    assert control.status_code == 200
    assert control.json()["items"][0]["quantity"] == 10


def test_registro_un_dia_antes_de_cumplir_dieciocho(api):
    # CA-01.5, CA-01.7, RN-03: se requieren 18 años cumplidos y se señala la fecha inválida.
    hoy = date.today()
    dia = 28 if (hoy.month, hoy.day) == (2, 29) else hoy.day
    ultimo_nacimiento_admitido = hoy.replace(year=hoy.year - 18, day=dia)
    nacimiento_menor = ultimo_nacimiento_admitido + timedelta(days=1)
    datos = {
        "name": "Cliente de Prueba",
        "email": "registro-edad-limite@example.com",
        "password": "Password123",
        "password_confirm": "Password123",
        "birth_date": nacimiento_menor.isoformat(),
    }
    respuesta = api.post("/api/auth/register", json=datos)
    assert respuesta.status_code == 400
    assert respuesta.json()["errors"]["birth_date"].strip()

    control = api.post(
        "/api/auth/register",
        json={**datos, "birth_date": ultimo_nacimiento_admitido.isoformat()},
    )
    assert control.status_code == 201
