"""Lab 7.2 · El mismo flujo en mobile web: Playwright emulando un Pixel 7.

La emulación ajusta el viewport, el user agent, el toque y la escala de pantalla.
El navegador sigue siendo el Chromium de escritorio: no reemplaza probar en un teléfono real.
"""
from decimal import Decimal
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from data.generador import generar_productos
from tests.web.conftest import iniciar_sesion
from tests.web.pages.paginas import CarritoPage, LoginPage, ProductoPage

DISPOSITIVO = "Pixel 7"


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, playwright):
    return {**browser_context_args, **playwright.devices[DISPOSITIVO]}


def test_login_en_el_telefono(page: Page, cliente_sintetico):  # ejemplo
    LoginPage(page).abrir().iniciar_sesion(cliente_sintetico["email"], cliente_sintetico["password"])

    expect(page).to_have_url("/")
    assert page.viewport_size["width"] < 760  # se aplica el diseño para pantallas chicas
    expect(page.locator("#user-name")).to_have_text(cliente_sintetico["name"])


def test_carrito_en_el_telefono(page: Page, cliente_sintetico):
    iniciar_sesion(page, cliente_sintetico["email"], cliente_sintetico["password"])
    cantidad = 2
    ProductoPage(page).abrir(cliente_sintetico["product_ids"][1]).agregar(cantidad)

    # CA-09.2 a CA-09.5 y RN-08: calcular los importes sin cupón desde el dataset.
    precio = Decimal(str(generar_productos(3, seed=19)[1]["price"]))
    subtotal = cantidad * precio
    envio = 0 if subtotal > 999 else 99
    total = subtotal + envio

    carrito = CarritoPage(page).abrir()
    expect(carrito.subtotal).to_have_text(f"${subtotal:,.2f}")
    expect(carrito.envio).to_have_text("Gratis" if envio == 0 else f"${envio:,.2f}")
    expect(carrito.total).to_have_text(f"${total:,.2f}")

    captura = Path(__file__).resolve().parents[2] / "evidencias" / "mobile_web_carrito.png"
    captura.parent.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=captura, full_page=True)
