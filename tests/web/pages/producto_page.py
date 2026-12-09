from playwright.sync_api import Page, expect


class ProductoPage:
    def __init__(self, page: Page):
        self.page = page
        self.cantidad = page.get_by_role("spinbutton", name="Cantidad", exact=True)
        self.agregar = page.get_by_role("button", name="Agregar al carrito", exact=True)
        self.aviso = page.get_by_role("status")

    def abrir(self, producto_id: int) -> None:
        self.page.goto(f"/productos/{producto_id}")

    def agregar_al_carrito(self, cantidad: int) -> None:
        self.cantidad.fill(str(cantidad))
        self.agregar.click()
        expect(self.aviso).to_have_text("Producto agregado al carrito")
