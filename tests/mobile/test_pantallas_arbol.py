"""Lab 7.1 · Comprobar los Screen Objects sin dispositivo, con el árbol de cada pantalla.

Corren en cualquier equipo con el entorno de la sesión 4: no necesitan emulador ni Appium.
Solo comprueban localizadores y lecturas; las acciones se comprueban en el emulador.
Los árboles están en mobile/pantallas/ (XML y captura de cada pantalla).
"""
from tests.mobile.arbol import arbol
from tests.mobile.pantallas import CarritoScreen, CatalogoScreen, pesos


def test_catalogo_muestra_al_cliente():  # ejemplo
    catalogo = CatalogoScreen(arbol("catalogo")).esperar_carga()

    assert catalogo.usuario() == "Zoé Armas"  # el cliente sintético (semilla 19)


def test_catalogo_muestra_el_contador_del_carrito():
    # CA-06.5: catalogo.png muestra 0 unidades y catalogo_busqueda.png muestra 2.
    assert CatalogoScreen(arbol("catalogo")).carrito() == 0
    assert CatalogoScreen(arbol("catalogo_busqueda")).carrito() == 2


def test_carrito_muestra_cantidad_subtotal_envio_y_total():
    # CA-09.1 a CA-09.4, RN-08: dos unidades sin descuento en carrito.png,
    # a $10,447.71 cada una según la captura catalogo_busqueda.png.
    carrito = CarritoScreen(arbol("carrito")).esperar_carga()
    cantidad = 2
    subtotal = cantidad * 10_447.71
    envio = 0 if subtotal > 999 else 99
    total = subtotal + envio

    assert carrito.cantidad("Producto de prueba 2 Segundo") == cantidad
    assert carrito.subtotal() == f"Subtotal: {pesos(subtotal)}"
    assert carrito.envio() == f"Envío: {'Gratis' if envio == 0 else pesos(envio)}"
    assert carrito.total() == f"Total: {pesos(total)}"
