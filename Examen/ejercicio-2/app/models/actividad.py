from dataclasses import dataclass


@dataclass
class Actividad:
    id: int
    nombre: str
    nivel: str
    dia: str
    hora: str
    duracion_minutos: int
    monitor_id: int