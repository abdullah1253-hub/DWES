from dataclasses import dataclass

from app.models.actividad import Actividad

@dataclass
class Monitor:
    id: int
    nombre: str
    apellidos: str
    especialidad: str
    actividades: list[Actividad]

    def nombre_completo(self):
        return f"{self.nombre} {self.apellidos}"

    def __str__(self):
        return f"{self.nombre} {self.apellidos} ({self.especialidad}) · {len(self.actividades)} actividades"

    def __eq__(self, value):
        if isinstance(value, Monitor):
            if self.id == value.id:
                return True
        return False