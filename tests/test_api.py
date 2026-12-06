import logging

import requests

# URL base de la API pública de práctica
BASE_URL = "https://jsonplaceholder.typicode.com"

logger = logging.getLogger(__name__)


def test_api_01_get_post():
    # GET: obtener un recurso existente
    logger.info("GET %s/posts/1", BASE_URL)
    respuesta = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    assert respuesta.status_code == 200, f"ERROR: Código esperado 200, obtenido: {respuesta.status_code}"

    datos = respuesta.json()
    # Valida la estructura de la respuesta: tienen que estar estos campos
    for campo in ("userId", "id", "title", "body"):
        assert campo in datos, f'ERROR: Falta el campo "{campo}" en la respuesta'
    assert datos["id"] == 1, f"ERROR: Id esperado 1, obtenido: {datos['id']}"


def test_api_02_post_crear_recurso():
    # POST: crear un recurso nuevo
    nuevo_post = {"title": "Post de prueba", "body": "Contenido de prueba", "userId": 1}
    logger.info("POST %s/posts con datos: %s", BASE_URL, nuevo_post)
    respuesta = requests.post(f"{BASE_URL}/posts", json=nuevo_post, timeout=10)

    assert respuesta.status_code == 201, f"ERROR: Código esperado 201, obtenido: {respuesta.status_code}"

    datos = respuesta.json()
    # La API devuelve lo que enviamos, más el id asignado
    assert datos["title"] == nuevo_post["title"], f"ERROR: Título inesperado: {datos['title']}"
    assert datos["userId"] == nuevo_post["userId"], f"ERROR: userId inesperado: {datos['userId']}"
    assert "id" in datos, 'ERROR: La respuesta no trae el campo "id"'


def test_api_03_delete_recurso():
    # DELETE: eliminar un recurso existente
    logger.info("DELETE %s/posts/1", BASE_URL)
    respuesta = requests.delete(f"{BASE_URL}/posts/1", timeout=10)

    assert respuesta.status_code == 200, f"ERROR: Código esperado 200, obtenido: {respuesta.status_code}"


def test_api_04_get_recurso_inexistente():
    # Escenario de error: un recurso que no existe tiene que dar 404
    logger.info("GET %s/posts/99999", BASE_URL)
    respuesta = requests.get(f"{BASE_URL}/posts/99999", timeout=10)

    assert respuesta.status_code == 404, f"ERROR: Código esperado 404, obtenido: {respuesta.status_code}"