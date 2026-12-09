from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.correo = page.get_by_label("Correo electrónico", exact=True)
        self.contrasena = page.get_by_label("Contraseña", exact=True)
        self.entrar = page.get_by_role("button", name="Entrar", exact=True)

    def iniciar_sesion(self, correo: str, contrasena: str) -> None:
        self.page.goto("/login")
        self.correo.fill(correo)
        self.contrasena.fill(contrasena)
        self.entrar.click()
        self.page.wait_for_url("**/")
