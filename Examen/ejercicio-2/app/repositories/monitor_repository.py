import csv
from pathlib import Path

from app.models.monitor import Monitor


from app.repositories.actividad_repository import leer_actividades

CARPETA_DATOS = Path(__file__).resolve().parent.parent.parent / "data"


def leer_monitores():
    actividades = leer_actividades()
    monitores = []
    with (CARPETA_DATOS / "monitores.csv").open(encoding="utf-8", newline="") as f:
        for fila in csv.DictReader(f):
            monitor_id = int(fila["id"])
            # Cada monitor lleva la lista de SUS actividades.
            suyas = []
            for actividad in actividades:
                if actividad["monitor_id"] == monitor_id:
                    suyas.append(actividad)
            monitores.append(Monitor(
                id = monitor_id,
                nombre = fila["nombre"],
                apellidos = fila["apellidos"],
                especialidad = fila["especialidad"],
                actividades = suyas,
            ))
    return monitores


def monitor_por_id():
    for candidato in leer_monitores():
        if candidato["id"] == monitor_por_id:
            monitor = candidato