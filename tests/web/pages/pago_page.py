import re

from playwright.sync_api import Page, expect


class PagoPage:
    def __init__(self, page: Page):
        self.total_a_pagar = page.locator("#pay-total")
        self.titular = page.get_by_label("Nombre del titular", exact=True)
        self.numero = page.get_by_label("Número de tarjeta", exact=True)
        self.vencimiento = page.get_by_label("Vencimiento (MM/AA)", exact=True)
        self.cvv = page.get_by_label("CVV", exact=True)
        self.pagar = page.get_by_role("button", name="Pagar", exact=True)
        self.confirmacion = page.locator("#confirmation")
        self.ultimos_digitos = self.confirmacion.locator("#confirm-last4")
        self.error = page.get_by_role("alert")

    def enviar_pago(self, *, titular: str, numero: str, vencimiento: str, cvv: str) -> None:
        expect(self.total_a_pagar).to_have_text(re.compile(r"\S"))
        self.titular.fill(titular)
        self.numero.fill(numero)
        self.vencimiento.fill(vencimiento)
        self.cvv.fill(cvv)
        self.pagar.click()
