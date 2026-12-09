"""Lab 7.2 · El mismo flujo en mobile web: Playwright emulando un Pixel 7.

La emulación ajusta el viewport, el user agent, el toque y la escala de pantalla.
El navegador sigue siendo el Chromium de escritorio: no reemplaza probar en un teléfono real.
"""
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


def pesos(valor: float) -> str:
    return f"${valor:,.2f}"


def test_flujo_de_compra_en_el_telefono(page: Page, cliente_sintetico):  # HU-06, HU-07, RN-08
    producto_id = cliente_sintetico["product_ids"][1]
    precio = generar_productos(3, seed=19)[1]["price"]  # el mismo dataset que carga la fixture
    iniciar_sesion(page, cliente_sintetico["email"], cliente_sintetico["password"])

    ProductoPage(page).abrir(producto_id).agregar(2)
    carrito = CarritoPage(page).abrir()

    expect(carrito.subtotal).to_have_text(pesos(2 * precio))
    expect(carrito.envio).to_have_text("Gratis")
    expect(carrito.total).to_have_text(pesos(2 * precio))
    page.screenshot(path="evidencias/mobile_web_carrito.png", full_page=True)
