from playwright.sync_api import Page, expect


def test_aviso_ultimas_unidades(page: Page, producto_ultimas_unidades: int):
    page.goto(f"/productos/{producto_ultimas_unidades}")
    expect(page.get_by_text("¡Últimas unidades!")).to_be_visible()
