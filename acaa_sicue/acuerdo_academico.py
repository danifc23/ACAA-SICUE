from dataclasses import dataclass
from .tipo_asignatura import TipoAsignatura


@dataclass(frozen=True)
class Asignatura:
    codigo: str
    universidad: str
    nombre: str
    ects: float
    tipo: TipoAsignatura
    semestre: int
    competencias: tuple[str, ...]
    temario: tuple[str, ...]


@dataclass(eq=False)
class AcuerdoAcademico:
    estudiante: str
    facultad_origen: str
    facultad_destino: str
    plan_academico_origen: str
    asignaturas_origen: tuple[Asignatura, ...]
    asignaturas_destino: tuple[Asignatura, ...]
    correspondencias: tuple[tuple[Asignatura, Asignatura], ...]
