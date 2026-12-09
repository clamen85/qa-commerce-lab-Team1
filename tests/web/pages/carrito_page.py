from playwright.sync_api import Page


class CarritoPage:
    def __init__(self, page: Page):
        self.page = page
        self.productos = page.get_by_role("region", name="Productos en el carrito")
        resumen = page.get_by_role("complementary", name="Resumen de compra")
        self.total = resumen.locator("#sum-total")
        self.descuento = resumen.locator("#sum-discount")
        self.cupon = resumen.get_by_label("Cupón", exact=True)
        self.aplicar = resumen.get_by_role("button", name="Aplicar", exact=True)
        self.checkout = resumen.get_by_role("link", name="Continuar al checkout", exact=True)

    def abrir(self) -> None:
        self.page.goto("/carrito")

    def aplicar_cupon(self, codigo: str) -> None:
        self.productos.get_by_role("spinbutton").first.wait_for()
        self.cupon.fill(codigo)
        self.aplicar.click()

    def continuar_al_checkout(self) -> None:
        self.checkout.click()
