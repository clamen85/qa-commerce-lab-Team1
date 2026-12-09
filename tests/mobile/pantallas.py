"""Screen Objects de la app Android: el patrón Page Object aplicado a pantallas móviles.

Cada clase expone lo que el usuario hace y ve en una pantalla y esconde los localizadores.
Las acciones que llaman a la API esperan a que la pantalla cambie con esperar(), que vuelve
a buscar los elementos en cada intento (nunca guarda referencias que pueden quedar obsoletas).
"""
import re

from tests.mobile.conftest import esperar, ocultar_teclado, por_descripcion, por_id


def pesos(valor: float) -> str:
    """Formato de dinero de la app: $1,299.00"""
    return f"${valor:,.2f}"


def texto(d, localizador) -> str:
    """Lectura directa: para usar dentro de las condiciones de esperar()."""
    return d.find_element(*localizador).text


def elemento(d, localizador):
    """Espera a que el elemento exista (y cierra el aviso del sistema si aparece)."""
    return esperar(d, lambda drv: drv.find_element(*localizador))


def leer(d, localizador) -> str:
    return elemento(d, localizador).text


def escribir(d, localizador, valor: str) -> None:
    campo = elemento(d, localizador)
    campo.clear()
    campo.send_keys(valor)


class LoginScreen:
    def __init__(self, driver):
        self.driver = driver

    def iniciar_sesion(self, servidor: str, email: str, password: str) -> None:
        escribir(self.driver, por_descripcion("Servidor"), servidor)
        escribir(self.driver, por_descripcion("Correo electrónico"), email)
        escribir(self.driver, por_descripcion("Contraseña"), password)
        ocultar_teclado(self.driver)
        elemento(self.driver, por_descripcion("Entrar")).click()

    def error(self) -> str:
        """Espera a que aparezca el mensaje de error y lo devuelve."""
        return esperar(self.driver, lambda d: texto(d, por_id("login_error")) or None)


class CatalogoScreen:
    def __init__(self, driver):
        self.driver = driver

    def esperar_carga(self) -> "CatalogoScreen":
        esperar(self.driver, lambda d: texto(d, por_id("catalog_info")).endswith("productos"))
        return self

    def usuario(self) -> str:
        return leer(self.driver, por_id("catalog_user"))

    def buscar(self, consulta: str) -> list[str]:
        """Busca y devuelve los nombres de los productos que aparecen."""
        antes = leer(self.driver, por_id("catalog_info"))
        escribir(self.driver, por_descripcion("Buscar producto"), consulta)
        ocultar_teclado(self.driver)
        elemento(self.driver, por_descripcion("Buscar")).click()
        esperar(self.driver, lambda d: texto(d, por_id("catalog_info")) != antes)
        return [e.text for e in self.driver.find_elements(*por_id("item_name"))]

    def carrito(self) -> int:
        """Unidades que muestra el botón "Carrito (n)". Al abrir la pantalla llega vacío."""
        m = esperar(self.driver, lambda d: re.fullmatch(r"Carrito \((\d+)\)", texto(d, por_descripcion("Carrito"))))
        return int(m.group(1))

    def agregar(self, nombre: str) -> None:
        antes = self.carrito()
        elemento(self.driver, por_descripcion(f"Agregar {nombre} al carrito")).click()
        esperar(self.driver, lambda _: self.carrito() == antes + 1)

    def abrir_carrito(self) -> "CarritoScreen":
        elemento(self.driver, por_descripcion("Carrito")).click()
        return CarritoScreen(self.driver).esperar_carga()


class CarritoScreen:
    def __init__(self, driver):
        self.driver = driver

    def esperar_carga(self) -> "CarritoScreen":
        esperar(self.driver, lambda d: texto(d, por_descripcion("Total")).startswith("Total: $"))
        return self

    def _valor(self, descripcion: str) -> str:
        """Texto después de los dos puntos: "Subtotal: $10.00" → "$10.00"."""
        return leer(self.driver, por_descripcion(descripcion)).split(": ", 1)[1]

    def subtotal(self) -> str:
        return self._valor("Subtotal")

    def envio(self) -> str:
        return self._valor("Envío")

    def total(self) -> str:
        return self._valor("Total")

    def cantidad(self) -> int:
        return int(leer(self.driver, por_id("cart_item_qty")))

    def aumentar(self, nombre: str) -> None:
        antes = self.total()
        elemento(self.driver, por_descripcion(f"Aumentar {nombre}")).click()
        esperar(self.driver, lambda _: self.total() != antes)  # el total lo recalcula la API
