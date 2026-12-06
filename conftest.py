import re
from datetime import datetime
from pathlib import Path

import logging

import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

logger = logging.getLogger(__name__)


# @pytest.fixture define una función setup/teardown reutilizable para los tests
@pytest.fixture
def driver():
    # ChromeDriverManager().install() descarga e instala automáticamente la versión
    # del ChromeDriver correspondiente a tu navegador Chrome instalado
    service = Service(ChromeDriverManager().install())

    # Objeto de opciones para configurar el comportamiento inicial del navegador
    opciones = webdriver.ChromeOptions()

    # Desactivo el gestor y el aviso de contraseñas de Chrome, que tapaba el carrito
    opciones.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })

    # Modo incógnito: cada test arranca sin datos guardados de otras sesiones
    opciones.add_argument("--incognito")

    # Chrome se abre maximizado en toda la pantalla
    opciones.add_argument("--start-maximized")

    # Instanciamos Chrome pasando el servicio y las opciones.
    # No usamos implicitly_wait: la sincronización se maneja con esperas explícitas
    driver = webdriver.Chrome(service=service, options=opciones)
    logger.info("Chrome iniciado")

    # 'yield' entrega el navegador al test que lo pidió; el test corre en este punto
    yield driver

    # TEARDOWN: lo que va después del 'yield' se ejecuta al terminar el test.
    # .quit() cierra las ventanas del navegador y finaliza el proceso del driver
    driver.quit()
    logger.info("Chrome cerrado")

@pytest.fixture
def driver_logueado(driver):
    """Entrega el navegador ya logueado y parado en la página de inventario."""

    # Abre el login e ingresa con credenciales válidas (usa el Page Object)
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.hacer_login("standard_user", "secret_sauce")

    # Espera explícita: que cargue la página de inventario antes de seguir
    InventoryPage(driver).esperar_carga()

    return driver

# Carpeta donde se guardan las capturas de los tests fallidos
CARPETA_CAPTURAS = Path(__file__).resolve().parent / "reports" / "capturas"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Se ejecuta después de cada test. Si falló, saca una captura de pantalla,
    la guarda con fecha/hora y nombre del test, y la incluye en el reporte HTML.
    """
    outcome = yield
    reporte = outcome.get_result()

    # "call" es la fase en la que corre el test en sí
    if reporte.when == "call" and reporte.failed:
        driver = item.funcargs.get("driver")

        if driver is not None:
            CARPETA_CAPTURAS.mkdir(parents=True, exist_ok=True)

            # Nombre: fecha_hora_nombre-del-test.png (sin caracteres raros)
            fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_test = re.sub(r"[^\w\-]", "_", item.name)
            ruta = CARPETA_CAPTURAS / f"{fecha_hora}_{nombre_test}.png"

            # Guarda el archivo y también lo incrusta en el reporte
            driver.save_screenshot(str(ruta))
            extras = getattr(reporte, "extras", [])
            extras.append(pytest_html.extras.png(driver.get_screenshot_as_base64()))
            reporte.extras = extras