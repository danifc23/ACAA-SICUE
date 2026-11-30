from dataclasses import dataclass
from .tipo_asignatura import TipoAsignatura
from .guia_docente import GuiaDocente


@dataclass(eq=False)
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

    def __eq__(self, otra):
        if not isinstance(otra, Asignatura):
            return NotImplemented

        return (
            self.codigo == otra.codigo
            and self.universidad == otra.universidad
        )
