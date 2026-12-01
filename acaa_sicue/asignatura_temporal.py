from dataclasses import dataclass
from .tipo_asignatura import TipoAsignatura
from .guia_docente_temporal import GuiaDocente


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

