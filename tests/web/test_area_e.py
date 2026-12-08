import re

from playwright.sync_api import Page, expect

from tests.web.conftest import iniciar_sesion


def test_luis_abre_el_detalle_desde_sus_ordenes(page: Page):
    iniciar_sesion(page, "luis.perez@example.com", "Password123")
    page.get_by_role("link", name="Mis órdenes").click()

    expect(page.get_by_role("heading", name="Mis órdenes", exact=True)).to_be_visible()
    tabla = page.get_by_role("table")
    enlace = page.get_by_role("link", name="#1", exact=True)
    orden = tabla.get_by_role("row").filter(has=enlace)
    expect(orden.get_by_role("cell", name="Pagada", exact=True)).to_be_visible()

    enlace.click()
    expect(page).to_have_url("/ordenes/1")
    expect(page.get_by_role("heading", name="Orden #1", exact=True)).to_be_visible()
    producto = page.get_by_role("row").filter(
        has=page.get_by_role("cell", name="Audífonos Pro ANC", exact=True),
    )
    expect(producto.get_by_role("cell", name="1", exact=True)).to_be_visible()


def test_luis_cancela_una_orden_recien_pagada(page: Page, orden_recien_pagada: int):
    iniciar_sesion(page, "luis.perez@example.com", "Password123")
    page.goto("/productos/9")
    expect(page.get_by_role("paragraph").filter(has_text=re.compile(r"^Disponibles: 25$"))).to_be_visible()

    page.goto(f"/ordenes/{orden_recien_pagada}")
    expect(page.get_by_role("paragraph").filter(has_text=re.compile(r"^Estado: Pagada$"))).to_be_visible()
    cancelar = page.get_by_role("button", name="Cancelar orden", exact=True)
    page.on("dialog", lambda d: d.accept())
    cancelar.click()

    expect(page.get_by_role("status")).to_have_text("La orden fue cancelada")
    expect(page.get_by_role("paragraph").filter(has_text=re.compile(r"^Estado: Cancelada$"))).to_be_visible()
    expect(cancelar).to_have_count(0)

    page.goto("/productos/9")
    expect(page.get_by_role("paragraph").filter(has_text=re.compile(r"^Disponibles: 26$"))).to_be_visible()
