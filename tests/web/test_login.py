from playwright.sync_api import Page, expect

from tests.web.conftest import iniciar_sesion


def test_login_valido_muestra_el_nombre(page: Page):
    iniciar_sesion(page, "ana.garcia@example.com", "Password123")

    navegacion = page.get_by_role("navigation", name="Principal")
    expect(navegacion.get_by_text("Ana García", exact=True)).to_be_visible()
    expect(navegacion.get_by_role("button", name="Cerrar sesión")).to_be_visible()


def test_login_invalido_muestra_el_mensaje_generico(page: Page):
    page.goto("/login")
    page.get_by_label("Correo electrónico").fill("luis.perez@example.com")
    page.get_by_label("Contraseña").fill("ClaveIncorrecta123")
    page.get_by_role("button", name="Entrar").click()

    expect(page.get_by_role("alert")).to_have_text("Correo o contraseña incorrectos")
    expect(page).to_have_url("/login")
