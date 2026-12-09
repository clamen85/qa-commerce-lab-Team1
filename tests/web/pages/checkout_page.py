from playwright.sync_api import Page


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        resumen = page.get_by_role("complementary", name="Resumen de la orden")
        self.productos = resumen.get_by_role("listitem")
        self.calle = page.get_by_label("Calle y número", exact=True)
        self.colonia = page.get_by_label("Colonia", exact=True)
        self.ciudad = page.get_by_label("Ciudad", exact=True)
        self.estado = page.get_by_label("Estado", exact=True)
        self.codigo_postal = page.get_by_label("Código postal", exact=True)
        self.telefono = page.get_by_label("Teléfono de contacto", exact=True)
        self.confirmar = page.get_by_role("button", name="Confirmar y pagar", exact=True)

    def abrir(self) -> None:
        self.page.goto("/checkout")

    def confirmar_direccion(
        self, *, calle: str, colonia: str, ciudad: str, estado: str,
        codigo_postal: str, telefono: str,
    ) -> None:
        self.productos.first.wait_for()
        self.calle.fill(calle)
        self.colonia.fill(colonia)
        self.ciudad.fill(ciudad)
        self.estado.fill(estado)
        self.codigo_postal.fill(codigo_postal)
        self.telefono.fill(telefono)
        self.confirmar.click()
        self.page.wait_for_url("**/pago/*")
