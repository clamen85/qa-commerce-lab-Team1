"""Lab 7.1 · Comprobar los Screen Objects sin dispositivo, con el árbol de cada pantalla.

Corren en cualquier equipo con el entorno de la sesión 4: no necesitan emulador ni Appium.
Solo comprueban localizadores y lecturas; las acciones se comprueban en el emulador.
"""
from tests.mobile.arbol import arbol
from tests.mobile.pantallas import CarritoScreen, CatalogoScreen


def test_catalogo_muestra_al_cliente():  # ejemplo
    catalogo = CatalogoScreen(arbol("catalogo")).esperar_carga()

    assert catalogo.usuario() == "Zoé Armas"  # el cliente sintético (semilla 19)


def test_contador_del_carrito():
    assert CatalogoScreen(arbol("catalogo")).carrito() == 0
    assert CatalogoScreen(arbol("catalogo_busqueda")).carrito() == 2


def test_lecturas_del_carrito():
    carrito = CarritoScreen(arbol("carrito")).esperar_carga()

    assert carrito.cantidad() == 2
    assert carrito.subtotal() == "$20,895.42"
    assert carrito.envio() == "Gratis"
    assert carrito.total() == "$20,895.42"
