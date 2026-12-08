import pytest
from playwright.sync_api import Page, expect

from tests.web.conftest import iniciar_sesion


@pytest.mark.parametrize(
    ("correo", "nombre"),
    [
        pytest.param("ana.garcia@example.com", "Ana García", id="ana"),
        pytest.param("luis.perez@example.com", "Luis Pérez", id="luis"),
    ],
)
def test_login_valido_muestra_el_nombre(page: Page, correo: str, nombre: str):
    iniciar_sesion(page, correo, "Password123")

    expect(page).to_have_url("/")
    expect(page.get_by_role("heading", name="Catálogo", exact=True)).to_be_visible()
    navegacion = page.get_by_role("navigation", name="Principal")
    expect(navegacion).to_contain_text(nombre)
    expect(navegacion.get_by_role("button", name="Cerrar sesión")).to_be_visible()


def test_login_invalido_muestra_el_mensaje_generico(page: Page):
    page.goto("/login")
    page.get_by_label("Correo electrónico").fill("luis.perez@example.com")
    page.get_by_label("Contraseña").fill("ClaveIncorrecta123")
    page.get_by_role("button", name="Entrar").click()

    expect(page.get_by_role("alert")).to_have_text("Correo o contraseña incorrectos")
    expect(page).to_have_url("/login")
