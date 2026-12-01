from dataclasses import dataclass
from .tipo_asignatura import TipoAsignatura


@dataclass(frozen=True)
class GuiaDocente:
    codigo_asignatura: str
    universidad: str
    curso_academico: str
    contenido: bytes


@dataclass(frozen=True)
class Asignatura:
    codigo: str
    universidad: str
    nombre: str
    ects: float
    tipo: TipoAsignatura
    curso: int
    semestre: int
    requisitos: tuple[str, ...]
    competencias: tuple[str, ...]
    resultados_aprendizaje: tuple[str, ...]
    temario: tuple[str, ...]
    guia_docente: GuiaDocente


@dataclass(eq=False)
class AcuerdoAcademico:
    estudiante: str
    facultad_origen: str
    facultad_destino: str
    plan_academico_origen: str
    correspondencias: tuple[tuple[Asignatura, Asignatura], ...]
