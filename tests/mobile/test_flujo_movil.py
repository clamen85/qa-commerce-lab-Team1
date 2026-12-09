"""Lab 7.1 · Flujo de compra en la app nativa con Screen Objects y datos sintéticos."""
import pytest

from data.generador import generar_dataset
from tests.mobile import conftest as fixtures_moviles
from tests.mobile.conftest import guardar_evidencia
from tests.mobile.pantallas import CatalogoScreen, LoginScreen, pesos

pytestmark = pytest.mark.mobile


def test_cliente_sintetico_inicia_sesion(driver, servidor_movil, cliente_sintetico_movil):  # ejemplo
    LoginScreen(driver).iniciar_sesion(servidor_movil, cliente_sintetico_movil["email"],
                                       cliente_sintetico_movil["password"])

    catalogo = CatalogoScreen(driver).esperar_carga()
    assert catalogo.usuario() == cliente_sintetico_movil["name"]


@pytest.fixture
def cliente_flujo_movil(monkeypatch, request):
    """Fija el nombre y stock del segundo producto antes de cargar los datos del flujo."""
    def dataset_del_flujo(**opciones):
        dataset = generar_dataset(**opciones)
        dataset["products"][1].update(name="Producto de prueba 2", stock=5)
        return dataset

    with monkeypatch.context() as parche:
        parche.setattr(fixtures_moviles, "generar_dataset", dataset_del_flujo)
        return request.getfixturevalue("cliente_sintetico_movil")


def test_flujo_de_compra(driver, servidor_movil, cliente_flujo_movil, request):
    cliente = cliente_flujo_movil
    producto = cliente["productos"][1]
    nombre = producto["name"]
    precio = producto["price"]

    # CA-02.1 y CA-04.1: el cliente inicia sesión y encuentra el producto por nombre.
    LoginScreen(driver).iniciar_sesion(servidor_movil, cliente["email"], cliente["password"])
    catalogo = CatalogoScreen(driver).esperar_carga()
    assert catalogo.usuario() == cliente["name"]
    assert nombre in catalogo.buscar("Producto de prueba 2")

    # CA-06.3 y CA-06.5: cada alta suma una unidad al mismo producto.
    catalogo.agregar(nombre)
    assert catalogo.carrito() == 1
    catalogo.agregar(nombre)
    assert catalogo.carrito() == 2

    # CA-09.1 a CA-09.4 y RN-08: sin descuento, total = subtotal + envío.
    carrito = catalogo.abrir_carrito()
    subtotal = 2 * precio
    envio = 0 if subtotal > 999 else 99
    assert carrito.cantidad(nombre) == 2
    assert carrito.subtotal() == f"Subtotal: {pesos(subtotal)}"
    assert carrito.envio() == f"Envío: {'Gratis' if envio == 0 else pesos(envio)}"
    assert carrito.total() == f"Total: {pesos(subtotal + envio)}"
    guardar_evidencia(driver, request, "carrito_dos_unidades")

    # CA-07.1, CA-07.4 y RN-08: aumentar la cantidad recalcula los importes.
    carrito.aumentar(nombre)
    subtotal = 3 * precio
    envio = 0 if subtotal > 999 else 99
    assert carrito.cantidad(nombre) == 3
    assert carrito.total() == f"Total: {pesos(subtotal + envio)}"
