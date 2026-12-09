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
    _boton_carrito = por_descripcion("Carrito")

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

        def resultados(d):
            if texto(d, por_id("catalog_info")) != antes:
                return ([e.text for e in d.find_elements(*por_id("item_name"))],)

        nombres, = esperar(self.driver, resultados)
        return nombres

    def carrito(self) -> int:
        contador = esperar(
            self.driver,
            lambda d: re.fullmatch(r"Carrito \((\d+)\)", texto(d, self._boton_carrito)),
        )
        return int(contador[1])

    def agregar(self, nombre: str) -> None:
        antes = leer(self.driver, self._boton_carrito)
        elemento(self.driver, por_descripcion(f"Agregar {nombre} al carrito")).click()
        esperar(self.driver, lambda d: texto(d, self._boton_carrito) != antes)

    def abrir_carrito(self) -> "CarritoScreen":
        elemento(self.driver, self._boton_carrito).click()
        return CarritoScreen(self.driver).esperar_carga()


class CarritoScreen:
    def __init__(self, driver):
        self.driver = driver

    def esperar_carga(self) -> "CarritoScreen":
        esperar(self.driver, lambda d: texto(d, por_descripcion("Total")).strip())
        return self

    @staticmethod
    def _cantidades_visibles(d) -> dict[str, int] | None:
        # Cada fila del XML tiene un nombre y una cantidad, ambos sin content-desc.
        nombres = d.find_elements(*por_id("cart_item_name"))
        cantidades = d.find_elements(*por_id("cart_item_qty"))
        if len(nombres) != len(cantidades):
            return None
        return {nombre.text: int(cantidad.text) for nombre, cantidad in zip(nombres, cantidades)}

    def cantidad(self, nombre: str) -> int:
        return esperar(self.driver, lambda d: (self._cantidades_visibles(d) or {}).get(nombre))

    def subtotal(self) -> str:
        return leer(self.driver, por_descripcion("Subtotal"))

    def envio(self) -> str:
        return leer(self.driver, por_descripcion("Envío"))

    def total(self) -> str:
        return leer(self.driver, por_descripcion("Total"))

    def aumentar(self, nombre: str) -> None:
        self._cambiar_cantidad(nombre, "Aumentar")

    def disminuir(self, nombre: str) -> None:
        self._cambiar_cantidad(nombre, "Disminuir")

    def _cambiar_cantidad(self, nombre: str, accion: str) -> None:
        antes = self.cantidad(nombre)
        elemento(self.driver, por_descripcion(f"{accion} {nombre}")).click()

        def cantidad_actualizada(d):
            cantidades = self._cantidades_visibles(d)
            if cantidades is None:
                return False
            if nombre in cantidades:
                return cantidades[nombre] != antes
            return accion == "Disminuir" and antes == 1  # CA-07.3: la fila se elimina.

        esperar(self.driver, cantidad_actualizada)
