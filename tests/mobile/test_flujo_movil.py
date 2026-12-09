"""Lab 7.1 · Flujo de compra en la app nativa con Screen Objects y datos sintéticos."""
import pytest

from tests.mobile.conftest import guardar_evidencia
from tests.mobile.pantallas import CatalogoScreen, LoginScreen, pesos

pytestmark = pytest.mark.mobile


def test_cliente_sintetico_inicia_sesion(driver, servidor_movil, cliente_sintetico_movil):  # ejemplo
    LoginScreen(driver).iniciar_sesion(servidor_movil, cliente_sintetico_movil["email"],
                                       cliente_sintetico_movil["password"])

    catalogo = CatalogoScreen(driver).esperar_carga()
    assert catalogo.usuario() == cliente_sintetico_movil["name"]


def test_flujo_de_compra(driver, request, servidor_movil, cliente_sintetico_movil):  # HU-06, HU-07, RN-08
    producto = cliente_sintetico_movil["productos"][1]  # stock 5, precio > $999
    nombre, precio = producto["name"], producto["price"]
    LoginScreen(driver).iniciar_sesion(servidor_movil, cliente_sintetico_movil["email"],
                                       cliente_sintetico_movil["password"])
    catalogo = CatalogoScreen(driver).esperar_carga()

    assert catalogo.buscar("Producto de prueba 2") == [nombre]
    catalogo.agregar(nombre)
    catalogo.agregar(nombre)
    carrito = catalogo.abrir_carrito()

    assert carrito.cantidad() == 2
    assert carrito.subtotal() == pesos(2 * precio)        # oráculo: 2 × precio del dataset
    assert carrito.envio() == "Gratis"                     # RN-08: subtotal mayor a $999
    assert carrito.total() == pesos(2 * precio)
    guardar_evidencia(driver, request, "carrito_2_unidades")

    carrito.aumentar(nombre)

    assert carrito.cantidad() == 3
    assert carrito.total() == pesos(3 * precio)
