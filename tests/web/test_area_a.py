from playwright.sync_api import Page, expect


def llenar_registro(
    page: Page, nombre: str, correo: str, clave: str, confirmacion: str, nacimiento: str
) -> None:
    page.get_by_label("Nombre completo").fill(nombre)
    page.get_by_label("Correo electrónico").fill(correo)
    page.get_by_label("Contraseña", exact=True).fill(clave)
    page.get_by_label("Confirmar contraseña").fill(confirmacion)
    page.get_by_label("Fecha de nacimiento").fill(nacimiento)


def test_registro_valido_muestra_bienvenida_y_deja_sesion_activa(page: Page):
    page.goto("/registro")
    nombre = "Cliente de Prueba"
    llenar_registro(page, nombre, "cliente.s04@example.test", "CuentaQA123", "CuentaQA123", "1990-05-15")
    page.get_by_role("button", name="Crear cuenta").click()

    expect(page).to_have_url("/")
    expect(page.get_by_role("heading", name="Catálogo")).to_be_visible()
    expect(page.get_by_role("status")).to_have_text(f"Bienvenido, {nombre}")
    navegacion = page.get_by_role("navigation", name="Principal")
    expect(navegacion.get_by_text(nombre, exact=True)).to_be_visible()
    expect(navegacion.get_by_role("button", name="Cerrar sesión")).to_be_visible()


def test_registro_invalido_muestra_errores_y_conserva_datos_no_sensibles(page: Page):
    page.goto("/registro")
    nombre = "Cliente de Prueba"
    correo = "correo-invalido"
    nacimiento = "1990-05-15"
    llenar_registro(page, nombre, correo, "CuentaQA123", "OtraClave123", nacimiento)
    page.get_by_role("button", name="Crear cuenta").click()

    expect(page.locator('[data-error-for="email"]')).to_contain_text("formato válido")
    expect(page.locator('[data-error-for="password_confirm"]')).to_contain_text("no coinciden")
    expect(page).to_have_url("/registro")
    expect(page.get_by_label("Nombre completo")).to_have_value(nombre)
    expect(page.get_by_label("Correo electrónico")).to_have_value(correo)
    expect(page.get_by_label("Fecha de nacimiento")).to_have_value(nacimiento)
    expect(page.get_by_label("Contraseña", exact=True)).to_have_value("")
    expect(page.get_by_label("Confirmar contraseña")).to_have_value("")
