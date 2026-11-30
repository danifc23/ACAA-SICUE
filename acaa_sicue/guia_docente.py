from dataclasses import dataclass
from .formato_guia_docente import FormatoGuiaDocente


@dataclass(frozen=True)
class GuiaDocente:
    codigo_asignatura: str
    universidad: str
    curso_academico: str
    formato: FormatoGuiaDocente
    contenido: bytes
