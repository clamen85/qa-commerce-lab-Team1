from playwright.sync_api import Page, expect

from app.seed import PRODUCTS


def test_filtro_de_audio_y_orden_por_precio_ascendente(page: Page):
    page.goto("/")
    productos = page.get_by_role("region", name="Productos")
    expect(productos.get_by_role("link", name="Laptop Nébula 14")).to_be_visible()

    filtros = page.get_by_role("search")
    filtros.get_by_role("combobox", name="Categoría").select_option(label="Audio")
    filtros.get_by_role("combobox", name="Ordenar por").select_option(label="Precio: menor a mayor")
    filtros.get_by_role("button", name="Buscar").click()

    precios_y_nombres = [
        (precio, nombre)
        for nombre, _, precio, categoria, _, activo in PRODUCTS
        if categoria == "Audio" and activo
    ]
    nombres_ordenados = [nombre for _, nombre in sorted(precios_y_nombres, key=lambda producto: producto[0])]
    expect(productos.get_by_role("heading", level=2)).to_have_text(nombres_ordenados)


def test_ultima_pagina_muestra_el_restante_y_deshabilita_siguiente(page: Page):
    page.goto("/")
    productos = page.get_by_role("region", name="Productos")
    paginacion = page.get_by_role("navigation", name="Paginación")
    siguiente = paginacion.get_by_role("button", name="Siguiente")
    anterior = paginacion.get_by_role("button", name="Anterior")

    expect(paginacion.get_by_text("Página 1 de 2", exact=True)).to_be_visible()
    expect(productos.get_by_role("article")).to_have_count(20)
    expect(siguiente).to_be_enabled()
    siguiente.click()

    expect(paginacion.get_by_text("Página 2 de 2", exact=True)).to_be_visible()
    expect(productos.get_by_role("article")).to_have_count(18)
    expect(siguiente).to_be_disabled()
    expect(anterior).to_be_enabled()
