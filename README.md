# Proyecto Final: Framework de Automatización de Pruebas (SauceDemo + API)

## Propósito del proyecto

Framework de automatización de pruebas desarrollado como entrega final del curso de QA Automation (Talento Tech). Combina:

- **Pruebas de UI** con Selenium WebDriver sobre [saucedemo.com](https://www.saucedemo.com), usando el patrón **Page Object Model**.
- **Pruebas de API** con la biblioteca Requests sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com), incluyendo **encadenamiento de peticiones**.
- **Pruebas parametrizadas** con datos externos en un archivo CSV.
- **Reportes HTML**, capturas de pantalla automáticas en los fallos y **logging** de la ejecución.

## Tecnologías utilizadas

- Python 3.12
- Pytest (framework de testing)
- Selenium WebDriver (pruebas de UI)
- Requests (pruebas de API)
- pytest-html (reportes HTML)
- webdriver-manager (gestión automática del ChromeDriver)
- Git y GitHub (control de versiones, trabajo con ramas y pull requests)

## Estructura del proyecto

```
proyecto-final-automation-testing-carla-jimenez/
├── pages/                    # Page Object Model: una clase por página
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/
│   ├── test_saucedemo.py     # Pruebas de UI
│   └── test_api.py           # Pruebas de API
├── utils/
│   └── helpers.py            # Lector de archivos CSV
├── datos/
│   └── login_invalido.csv    # Datos de prueba (login inválido)
├── reports/
│   ├── reporte.html          # Reporte de la última ejecución
│   ├── reporte_con_fallo.html# Reporte de ejemplo con un test fallido
│   ├── ejecucion.log         # Log de la ejecución
│   └── capturas/             # Capturas automáticas de tests fallidos
├── conftest.py               # Fixtures (navegador, login) y captura en fallos
├── pytest.ini                # Configuración de pytest, reporte y logging
├── requirements.txt          # Dependencias
└── README.md
```

## Instalación de dependencias

1. Tener instalados **Python** y **Google Chrome**.
2. Clonar el repositorio:
   ```
   git clone https://github.com/Carliabi/proyecto-final-automation-testing-carla-jimenez.git
   cd proyecto-final-automation-testing-carla-jimenez
   ```
3. Instalar las dependencias:
   ```
   pip install -r requirements.txt
   ```

La primera ejecución descarga el ChromeDriver automáticamente, por lo que requiere conexión a internet.

## Cómo ejecutar las pruebas

Todas las pruebas (UI y API):

```
pytest -v
```

Si el comando `pytest` no es reconocido en Windows, usar `python -m pytest -v`.

Solo un grupo de pruebas:

```
pytest -v tests/test_saucedemo.py     # solo UI
pytest -v tests/test_api.py           # solo API
pytest -v -k test_09                  # solo login inválido (parametrizado)
```

El reporte HTML y el log se generan automáticamente gracias a la configuración de `pytest.ini`.

## Casos de prueba

### UI (SauceDemo)

| Test | Qué verifica |
|---|---|
| `test_01_login` | Login exitoso: URL con `/inventory.html`, título "Swag Labs" y sección "Products" |
| `test_02_verificar_catalogo` | Título de la página y de la sección |
| `test_03_productos_visibles` | Hay productos visibles; muestra nombre y precio del primero |
| `test_04_validar_interfaz` | El menú y el filtro están visibles |
| `test_05_agregar_producto_al_carrito` | El botón del primer producto cambia a "Remove" |
| `test_06_verificar_contador_carrito` | El contador del carrito muestra "1" |
| `test_07_navegar_carrito` | Se navega a `/cart.html` |
| `test_08_comprobar_producto_en_el_carrito` | El producto agregado aparece en el carrito |
| `test_09_login_invalido` (x5) | **Escenario negativo parametrizado con CSV:** usuario inexistente, clave incorrecta, usuario vacío, clave vacía y usuario bloqueado |

### API (JSONPlaceholder)

| Test | Qué verifica |
|---|---|
| `test_api_01_get_post` | GET: código 200 y estructura del JSON |
| `test_api_02_post_crear_recurso` | POST: código 201 y datos devueltos |
| `test_api_03_delete_recurso` | DELETE: código 200 |
| `test_api_04_get_recurso_inexistente` | GET de un recurso inexistente: código 404 |
| `test_api_05_encadenar_peticiones` | **Encadenamiento:** obtiene un usuario y usa su `id` para pedir sus posts, verificando que todos le pertenezcan |

Los tests son independientes entre sí: cada test de UI abre su propio navegador y no depende de otros.

## Cómo interpretar los reportes

**Reporte HTML (`reports/reporte.html`):** se abre con doble clic en el navegador. Muestra:

- **Resumen:** cantidad de tests pasados, fallados y duración total.
- **Tabla de resultados:** una fila por test, con su estado (*Passed* en verde, *Failed* en rojo), su nombre y su duración.
- **Detalle:** al hacer clic en una fila se despliega el log del test. En los tests fallidos también se ve el mensaje de error y la **captura de pantalla** del navegador.

Se regenera por completo en cada ejecución, así que refleja siempre la última corrida. `reports/reporte_con_fallo.html` es un reporte de ejemplo, generado a propósito con un test fallido, para mostrar cómo se ve una captura dentro del reporte.

![Reporte de pruebas](reports/reporte.png)

**Capturas automáticas (`reports/capturas/`):** cuando un test de UI falla se guarda una imagen del navegador, con el formato `fecha_hora_nombre-del-test.png`.

**Log (`reports/ejecucion.log`):** registro de los pasos clave de la ejecución (inicio y cierre del navegador, login, productos agregados, peticiones a la API). Cada línea trae fecha y hora, nivel (INFO, ERROR), el módulo de origen y el mensaje. Sirve para depurar un fallo.

## Control de versiones

El desarrollo se hizo con ramas por funcionalidad (`feature/page-objects`, `feature/datos-parametrizados`, `feature/capturas-y-logging`, `feature/api-tests`, `feature/readme`, `feature/api-encadenado`), fusionadas con `main` mediante pull requests.

## Autora

Carla Jimenez