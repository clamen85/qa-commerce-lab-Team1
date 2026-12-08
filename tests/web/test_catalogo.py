import re

from playwright.sync_api import Page, expect


def test_busqueda_por_nombre_muestra_solo_coincidencias(page: Page):
    page.goto("/")
    productos = page.get_by_role("region", name="Productos")
    expect(productos.get_by_role("link", name="Laptop Nébula 14")).to_be_visible()

    busqueda = page.get_by_role("search")
    busqueda.get_by_role("searchbox", name="Buscar").fill("Astro")
    busqueda.get_by_role("button", name="Buscar").click()
    expect(page).to_have_url(re.compile(r"[?&]search=Astro(?:&|$)"))

    esperados = ["Smartphone Astro X", "Smartphone Astro Lite", "Funda Antigolpes Astro"]
    expect(productos.get_by_role("heading", level=2)).to_have_count(len(esperados))
    for nombre in esperados:
        expect(productos.get_by_role("link", name=nombre, exact=True)).to_be_visible()


def test_producto_agotado_no_se_puede_agregar(page: Page):
    page.goto("/")
    nombre = "Disco SSD Externo 1 TB"
    productos = page.get_by_role("region", name="Productos")
    producto = productos.get_by_role("article").filter(
        has=page.get_by_role("heading", name=nombre, exact=True),
    )

    aviso = producto.get_by_role("paragraph").filter(has_text=re.compile(r"^Agotado$"))
    expect(aviso).to_be_visible()
    expect(producto.get_by_role("button", name=f"Agregar {nombre} al carrito")).to_be_disabled()
