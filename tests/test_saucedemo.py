from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
import pytest
from utils.helpers import leer_csv


def test_01_login(driver):
    # Este test prueba el login en sí, por eso lo hace de forma explícita
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.hacer_login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.esperar_carga()

    url_actual = driver.current_url
    titulo_pagina = driver.title
    titulo_seccion = inventory_page.obtener_titulo()

    assert "/inventory.html" in url_actual, f'ERROR: URL esperada con "/inventory.html", obtenida: {url_actual}'
    assert titulo_pagina == "Swag Labs", f'ERROR: Título de ventana esperado "Swag Labs", obtenido: {titulo_pagina}'
    assert titulo_seccion == "Products", f'ERROR: Título de sección esperado "Products", obtenido: {titulo_seccion}'


def test_02_verificar_catalogo(driver_logueado):
    inventory_page = InventoryPage(driver_logueado)

    titulo_pagina = driver_logueado.title
    titulo_seccion = inventory_page.obtener_titulo()

    assert titulo_pagina == "Swag Labs", f'ERROR: Título de ventana esperado "Swag Labs", obtenido: {titulo_pagina}'
    assert titulo_seccion == "Products", f'ERROR: Título de sección esperado "Products", obtenido: {titulo_seccion}'


def test_03_productos_visibles(driver_logueado):
    inventory_page = InventoryPage(driver_logueado)

    productos = inventory_page.obtener_productos()
    assert len(productos) > 0, "ERROR: No se encontraron productos visibles"

    nombre = inventory_page.obtener_nombre_primer_producto()
    precio = inventory_page.obtener_precio_primer_producto()
    print(f"Primer producto: {nombre} - {precio}")

    assert nombre != "", "ERROR: El primer producto no tiene nombre"
    assert precio.startswith("$"), f'ERROR: Precio esperado con "$", obtenido: {precio}'


def test_04_validar_interfaz(driver_logueado):
    inventory_page = InventoryPage(driver_logueado)

    assert inventory_page.menu_visible(), "ERROR: Menú no está visible"
    assert inventory_page.filtro_visible(), "ERROR: Filtro no está visible"


def test_05_agregar_producto_al_carrito(driver_logueado):
    inventory_page = InventoryPage(driver_logueado)

    inventory_page.agregar_primer_producto()
    inventory_page.esperar_boton_remove()   # espera explícita

    texto_boton = inventory_page.obtener_texto_boton_primer_producto()
    assert texto_boton.capitalize() == "Remove", f'ERROR: el botón no cambió a "Remove", obtenido: {texto_boton}'


def test_06_verificar_contador_carrito(driver_logueado):
    inventory_page = InventoryPage(driver_logueado)

    inventory_page.agregar_primer_producto()
    contador_carrito = inventory_page.obtener_contador_carrito()   # espera explícita

    assert contador_carrito == "1", f"ERROR: Se esperaba 1, obtuvo {contador_carrito}"


def test_07_navegar_carrito(driver_logueado):
    inventory_page = InventoryPage(driver_logueado)

    inventory_page.agregar_primer_producto()
    inventory_page.abrir_carrito()

    cart_page = CartPage(driver_logueado)
    cart_page.esperar_carga()   # espera explícita

    assert "/cart.html" in driver_logueado.current_url, "ERROR: No se redirigió a /cart.html"


def test_08_comprobar_producto_en_el_carrito(driver_logueado):
    inventory_page = InventoryPage(driver_logueado)

    # Guardo el nombre del primer producto y lo agrego
    nombre_producto = inventory_page.obtener_nombre_primer_producto()
    inventory_page.agregar_primer_producto()
    inventory_page.abrir_carrito()

    cart_page = CartPage(driver_logueado)
    cart_page.esperar_carga()
    producto_nombre_en_carrito = cart_page.obtener_nombre_producto()

    assert producto_nombre_en_carrito == nombre_producto, (
        f'ERROR: Producto esperado "{nombre_producto}", en el carrito: "{producto_nombre_en_carrito}"'
    )

# Datos de prueba: se leen del CSV, una fila por caso
DATOS_LOGIN_INVALIDO = leer_csv("login_invalido.csv")


@pytest.mark.parametrize(
    "usuario, clave, mensaje_esperado",
    [(fila["usuario"], fila["clave"], fila["mensaje_esperado"]) for fila in DATOS_LOGIN_INVALIDO],
    ids=[fila["caso"] for fila in DATOS_LOGIN_INVALIDO],
)
def test_09_login_invalido(driver, usuario, clave, mensaje_esperado):
    # Escenario negativo: el mismo test corre una vez por cada fila del CSV
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.hacer_login(usuario, clave)

    mensaje = login_page.obtener_mensaje_error()   # espera explícita

    assert mensaje_esperado in mensaje, f'ERROR: Mensaje esperado con "{mensaje_esperado}", obtenido: {mensaje}'
    assert "/inventory.html" not in driver.current_url, "ERROR: Se accedió al inventario con credenciales inválidas"