from dataclasses import dataclass
from .asignatura_temporal import Asignatura


@dataclass(eq=False)
class AcuerdoAcademico:
    estudiante: str
    facultad_origen: str
    facultad_destino: str
    plan_academico_origen: str
    correspondencias: tuple[tuple[Asignatura, Asignatura], ...]
