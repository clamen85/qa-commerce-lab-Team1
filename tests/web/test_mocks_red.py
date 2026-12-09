"""Lab 6.2 · Dobles de prueba en la red: simular respuestas de la API desde Playwright.

page.route() intercepta las peticiones del navegador y route.fulfill() responde
con datos inventados, sin llegar al servidor. Sirve para probar cómo reacciona
la interfaz ante situaciones difíciles de provocar: errores, listas vacías, datos extremos.
"""
import re

from playwright.sync_api import Page, expect

from tests.web.conftest import iniciar_sesion


def test_catalogo_con_error_del_servidor(page: Page):  # ejemplo
    page.route("**/api/products*", lambda route: route.fulfill(
        status=503, json={"detail": "Servicio no disponible"}))

    page.goto("/")

    expect(page.locator("#flash")).to_have_text("Servicio no disponible")


def test_sesion_vencida_al_agregar_al_carrito(page: Page):
    # CA-02.5, CA-06.1: una sesión vencida requiere volver a iniciar sesión.
    iniciar_sesion(page, "ana.garcia@example.com", "Password123")
    mensaje = "Tu sesión ha expirado. Vuelve a iniciar sesión."

    def responder_al_carrito(route):
        if route.request.method == "POST":
            route.fulfill(status=401, json={"detail": mensaje, "errors": None})
        else:
            route.continue_()

    page.route("**/api/cart/items", responder_al_carrito)
    agregar = page.get_by_role("button", name="Agregar Teclado Mecánico Kappa al carrito")
    with page.expect_response(
        lambda respuesta: respuesta.url.endswith("/api/cart/items")
        and respuesta.request.method == "POST"
    ) as peticion:
        agregar.click()

    assert peticion.value.status == 401
    expect(page).to_have_url(re.compile(r"/login(?:\?|$)"))
    expect(page.get_by_role("heading", name="Iniciar sesión")).to_be_visible()
    expect(page.locator("#flash")).to_be_visible()
    expect(page.locator("#flash")).to_have_text(mensaje)


def test_tarjeta_del_catalogo_con_nombre_de_200_caracteres(page: Page):
    # CA-03.1: la tarjeta conserva su contenido visible con un nombre largo.
    page.set_viewport_size({"width": 390, "height": 844})
    nombre = (
        "Estación de trabajo ergonómica para oficina en casa con soporte ajustable para portátil, "
        "bandeja para teclado, organizador de cables, base antideslizante y acabado en madera "
        "natural de tono claro y mate"
    )[:200]
    producto = {
        "id": 4,
        "name": nombre,
        "description": "Estación de trabajo ajustable.",
        "price": 199.5,
        "category": "Computación",
        "category_id": 1,
        "stock": 20,
        "available": True,
        "low_stock": False,
        "image": "/static/img/1.svg",
    }
    page.route(
        re.compile(r"/api/products\?"),
        lambda route: route.fulfill(
            status=200,
            json={"items": [producto], "page": 1, "page_size": 20, "total": 1},
        ),
    )

    page.goto("/")

    tarjeta = page.get_by_test_id("product-card")
    expect(tarjeta).to_have_count(1)
    expect(tarjeta.get_by_role("link", name=nombre, exact=True)).to_be_visible()
    expect(tarjeta.locator("img")).to_be_visible()
    expect(tarjeta.get_by_text("$199.50", exact=True)).to_be_visible()
    agregar = tarjeta.get_by_role("button", name=f"Agregar {nombre} al carrito", exact=True)
    expect(agregar).to_be_visible()
    expect(agregar).to_be_enabled()
    assert tarjeta.evaluate("""card => {
        const tarjeta = card.getBoundingClientRect();
        const cuadricula = card.parentElement.getBoundingClientRect();
        const titulo = card.querySelector('h2');
        return tarjeta.left >= cuadricula.left && tarjeta.right <= cuadricula.right
            && card.scrollWidth <= card.clientWidth
            && titulo.scrollWidth <= titulo.clientWidth;
    }"""), "La tarjeta o el nombre desbordan horizontalmente la cuadrícula"
