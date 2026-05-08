from dataclasses import dataclass


@dataclass(frozen=True)
class UnidadeCinema:
    codigo: int
    nome: str
    lotacao_maxima: int
    endereco: str
    cidade: str
    uf: str


@dataclass(frozen=True)
class Filme:
    codigo: int
    titulo: str
    duracao_minutos: int
    genero: str
    classificacao: str


@dataclass(frozen=True)
class SessaoCinema:
    codigo: int
    cinema_codigo: int
    filme_codigo: int
    sala: str
    horario: str
    publico_registrado: int
