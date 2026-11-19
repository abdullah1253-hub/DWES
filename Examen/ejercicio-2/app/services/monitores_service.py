
from app.repositories import monitor_repository


def listar():
    return monitor_repository.leer_monitores()

def buscar_por_id(id):
    return monitor_repository.monitor_por_id(id)