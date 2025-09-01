import time;
from behave import given,when,then;
from selenium import webdriver;
from selenium.webdriver.common.by import By;
from selenium.webdriver.support.ui import WebDriverWait;
from selenium.webdriver.support import expected_conditions as EC
import os


@given("que estoy en una pagina de cuentas")
def step_impl(context):
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()
    context.driver.get("https://askomdch.com/account")
    # context.driver.find_element(By.NAME, "Register").click()

@when("ingreso un nombre valido")
def step_impl(context):
    context.driver.find_element(By.ID,"reg_username").send_keys("Test Prueba")

@when("ingreso un correo electronico unico")
def step_impl(context):
    timestamp = str(int(time.time()))
    context.email = f"test{timestamp}@test.com"
    context.driver.find_element(By.ID,"reg_email").send_keys(context.email)

@when("ingreso una contraseña valida")
def step_impl(context):
    context.driver.find_element(By.ID,"reg_password").send_keys("PeperoniPizza123")

@when("hago clic en el boton de registrarme")
def step_impl(context):
    context.driver.find_element(By.XPATH, "//button[contains(text(),'Register')]").click()

@then("deberia cargar la pagina de perfil")
def step_impl(context):
    wait = WebDriverWait(context.driver, 20)

    # 1. Esperar a que la URL sea la de cuenta
    wait.until(EC.url_to_be("https://askomdch.com/account/"))

    # 2. Esperar a que aparezca el enlace Dashboard
    dashboard = wait.until(
        EC.visibility_of_element_located((By.LINK_TEXT, "Dashboard"))
    )

    # 3. Validar que esté visible
    assert dashboard.is_displayed(), "El registro no fue exitoso: no se encontró Dashboard"

    context.driver.quit()


# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import os

# @then("deberia cargar la pagina de perfil")
# def step_impl(context):
#     wait = WebDriverWait(context.driver, 30, poll_frequency=0.5)  # hasta 30s por la redirección lenta
#     try:
#         # 1) Espera que la URL sea /account/
#         wait.until(EC.url_to_be("https://askomdch.com/account/"))

#         # 2) Espera señales fuertes de que la cuenta está cargada
#         #    a) clases del body típicas de WooCommerce + usuario logueado
#         wait.until(lambda d: "woocommerce-account" in d.find_element(By.TAG_NAME, "body").get_attribute("class"))
#         wait.until(lambda d: "logged-in" in d.find_element(By.TAG_NAME, "body").get_attribute("class"))

#         #    b) y que exista el contenedor de navegación o contenido
#         wait.until(EC.any_of(
#             EC.presence_of_element_located((By.CSS_SELECTOR, "nav.woocommerce-MyAccount-navigation")),
#             EC.presence_of_element_located((By.CSS_SELECTOR, ".woocommerce-MyAccount-content"))
#         ))

#         # 3) Intenta ubicar elementos típicos del perfil (varios fallbacks)
#         possible_locators = [
#             (By.CSS_SELECTOR, "li.woocommerce-MyAccount-navigation-link--dashboard a"),
#             (By.LINK_TEXT, "Dashboard"),
#             (By.PARTIAL_LINK_TEXT, "Dashboard"),
#             (By.LINK_TEXT, "Log out"),
#             (By.LINK_TEXT, "Logout"),
#             (By.LINK_TEXT, "Cerrar sesión"),
#             (By.CSS_SELECTOR, "nav.woocommerce-MyAccount-navigation a[href*='/account/']"),
#         ]
#         found = False
#         for how, what in possible_locators:
#             try:
#                 el = context.driver.find_element(how, what)
#                 if el.is_displayed():
#                     found = True
#                     break
#             except Exception:
#                 pass

#         assert found, "No se encontró el menú/anchor del perfil (ej. Dashboard/Logout)."

#     except Exception as e:
#         # Guardar evidencia para depurar
#         try:
#             os.makedirs("artifacts", exist_ok=True)
#             context.driver.save_screenshot("artifacts/perfil_fallo.png")
#             with open("artifacts/perfil_source.html", "w", encoding="utf-8") as f:
#                 f.write(context.driver.page_source)
#         except Exception:
#             pass
#         raise AssertionError(f"No cargó la página de perfil. URL actual: {context.driver.current_url}. Error: {e}")
#     finally:
#         context.driver.quit()
