from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """Página de login de saucedemo: localizadores y acciones."""

    URL = "https://www.saucedemo.com"

    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, 10)

        # Localizadores (tuplas, como en el ejemplo del profe)
        self.username = (By.ID, "user-name")
        self.password = (By.ID, "password")
        self.login_button = (By.ID, "login-button")
        self.error_message = (By.CSS_SELECTOR, '[data-test="error"]')

    def abrir(self):
        """Abre la página de login."""
        self.driver.get(self.URL)

    def hacer_login(self, usuario, clave):
        """Escribe usuario y clave, y hace clic en Login."""
        self.espera.until(EC.visibility_of_element_located(self.username)).send_keys(usuario)
        self.driver.find_element(*self.password).send_keys(clave)
        self.driver.find_element(*self.login_button).click()

    def obtener_mensaje_error(self):
        """Espera a que aparezca el cartel de error y devuelve su texto."""
        return self.espera.until(EC.visibility_of_element_located(self.error_message)).text