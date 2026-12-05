import csv
from pathlib import Path

# Carpeta principal del proyecto (la que contiene "datos/")
RAIZ = Path(__file__).resolve().parent.parent


def leer_csv(nombre_archivo):
    """
    Lee un CSV de la carpeta datos/ y devuelve una lista de diccionarios,
    uno por fila, con los nombres de columna como claves.
    """

    ruta = RAIZ / "datos" / nombre_archivo

    with open(ruta, newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))