from src.models.entities import Filme
from src.services.filme_service import FilmeService


class FilmeController:
    def __init__(self, servico_filme: FilmeService) -> None:
        self.servico_filme = servico_filme

    def listar_filmes(self) -> list[Filme]:
        return self.servico_filme.listar_filmes()

    def cadastrar_filme(self, titulo: str, duracao_minutos: int, genero: str, classificacao: str) -> Filme:
        return self.servico_filme.cadastrar_filme(titulo, duracao_minutos, genero, classificacao)