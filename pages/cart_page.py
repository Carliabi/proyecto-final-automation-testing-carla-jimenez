from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    """
    Page Object de la página del carrito (/cart.html).
    """

    def __init__(self, driver):

        # Guardamos el driver y creamos la espera explícita.
        # Si el elemento se redibuja (stale), reintenta en vez de fallar.
        self.driver = driver
        self.espera = WebDriverWait(
            driver, 10, ignored_exceptions=[StaleElementReferenceException]
        )

        # -------------------------------------------------
        # LOCALIZADORES
        # -------------------------------------------------

        self.producto = (By.CLASS_NAME, "inventory_item_name")
        self.checkout_button = (By.ID, "checkout")

    # -----------------------------------------------------
    # INFORMACIÓN DE LA PÁGINA
    # -----------------------------------------------------

    def esperar_carga(self):
        """
        Espera a que la URL contenga /cart.html.
        """

        self.espera.until(EC.url_contains("/cart.html"))

    # -----------------------------------------------------
    # PRODUCTOS
    # -----------------------------------------------------

    def obtener_nombre_producto(self):
        """
        Devuelve el nombre del producto que aparece en el carrito.
        Vuelve a buscar el elemento en cada intento.
        """

        return self.espera.until(
            lambda driver: driver.find_element(*self.producto).text
        )

    # -----------------------------------------------------
    # CHECKOUT
    # -----------------------------------------------------

    def ir_a_checkout(self):
        """
        Hace click en el botón Checkout.
        """

        self.driver.find_element(*self.checkout_button).click()
        