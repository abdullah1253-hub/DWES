import csv
from pathlib import Path

from app.models.actividad import Actividad


CARPETA_DATOS = Path(__file__).resolve().parent.parent.parent / "data"


def leer_actividades():
    actividades = []
    with (CARPETA_DATOS / "actividades.csv").open(encoding="utf-8", newline="") as f:
        for fila in csv.DictReader(f):
            actividades.append(Actividad(
                id = int(fila["id"]),
                nombre = fila["nombre"],
                nivel = fila["nivel"],
                dia = fila["dia"],
                hora = fila["hora"],
                duracion_minutos = int(fila["duracion_minutos"]),
                monitor_id = int(fila["monitor_id"]),
            ))
    return actividades