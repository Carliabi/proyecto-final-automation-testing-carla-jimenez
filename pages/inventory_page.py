from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging 
logger = logging.getLogger(__name__)

class InventoryPage:
    """
    Page Object de la página de inventario.

    Contiene:
    - Localizadores de los elementos.
    - Acciones relacionadas con los productos.
    - Acciones relacionadas con el carrito.
    """

    def __init__(self, driver):

        # Guardamos el driver y creamos la espera explícita (máx. 10 segundos)
        self.driver = driver
        self.espera = WebDriverWait(driver, 10)

        # -------------------------------------------------
        # LOCALIZADORES
        # -------------------------------------------------

        # Logo "Swag Labs"
        self.logo = (By.CLASS_NAME, "app_logo")

        # Título "Products"
        self.page_title = (By.CLASS_NAME, "title")

        # Lista de productos
        self.productos = (By.CLASS_NAME, "inventory_item")

        # Botón del primer producto (para la espera de "Remove")
        self.boton_primer_producto = (By.CSS_SELECTOR, ".inventory_item button")

        # Botón del menú
        self.menu_button = (By.ID, "react-burger-menu-btn")
        
        # Filtro de productos
        self.filter_dropdown = (By.CLASS_NAME, "product_sort_container")

        # Link del carrito
        self.cart_link = (By.CLASS_NAME, "shopping_cart_link")

        # Contador del carrito
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")

    # -----------------------------------------------------
    # INFORMACIÓN DE LA PÁGINA
    # -----------------------------------------------------

    def esperar_carga(self):
        """
        Espera a que la URL contenga /inventory.html
        y a que haya al menos un producto visible.
        """

        self.espera.until(EC.url_contains("/inventory.html"))
        self.espera.until(EC.visibility_of_element_located(self.productos))
        logger.info("Página de inventario cargada con productos visibles")
        
    def obtener_logo(self):
        """
        Devuelve el texto del logo.
        """

        return self.driver.find_element(*self.logo).text

    def obtener_titulo(self):
        """
        Devuelve el título de la sección.
        """

        return self.driver.find_element(*self.page_title).text

    # -----------------------------------------------------
    # PRODUCTOS
    # -----------------------------------------------------

    def obtener_productos(self):
        """
        Devuelve todos los productos encontrados.
        """

        return self.driver.find_elements(*self.productos)

    def obtener_primer_producto(self):
        """
        Devuelve el primer producto de la lista.
        """

        return self.obtener_productos()[0]

    def obtener_nombre_primer_producto(self):
        """
        Obtiene el nombre del primer producto.
        """

        return self.obtener_primer_producto().find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).text

    def obtener_precio_primer_producto(self):
        """
        Obtiene el precio del primer producto.
        """

        return self.obtener_primer_producto().find_element(
            By.CLASS_NAME, "inventory_item_price"
        ).text

    # -----------------------------------------------------
    # AGREGAR PRODUCTO
    # -----------------------------------------------------

    def agregar_primer_producto(self):
        """
        Agrega el primer producto al carrito.
        """

        nombre = self.obtener_nombre_primer_producto()
        logger.info("Agregando al carrito el primer producto: %s", nombre)
        boton = self.obtener_primer_producto().find_element(By.TAG_NAME, "button")
        boton.click()

    def esperar_boton_remove(self):
        """
        Espera explícita: que el botón cambie a "Remove".
        """

        self.espera.until(
            EC.text_to_be_present_in_element(self.boton_primer_producto, "Remove")
        )

    def obtener_texto_boton_primer_producto(self):
        """
        Devuelve el texto actual del botón del primer producto.
        """

        return self.driver.find_element(*self.boton_primer_producto).text

    # -----------------------------------------------------
    # ELEMENTOS DE INTERFAZ
    # -----------------------------------------------------

    def menu_visible(self):
        """
        Comprueba si el botón del menú está visible.
        """

        return self.driver.find_element(*self.menu_button).is_displayed()

    def filtro_visible(self):
        """
        Comprueba si el filtro está visible.
        """

        return self.driver.find_element(*self.filter_dropdown).is_displayed()

    # -----------------------------------------------------
    # CARRITO
    # -----------------------------------------------------

    def obtener_contador_carrito(self):
        """
        Espera a que aparezca el contador y devuelve su número.
        """

        return self.espera.until(
            EC.visibility_of_element_located(self.cart_badge)
        ).text

    def abrir_carrito(self):
        """
        Hace click en el carrito.
        """

        logger.info("Abriendo el carrito")
        self.driver.find_element(*self.cart_link).click()