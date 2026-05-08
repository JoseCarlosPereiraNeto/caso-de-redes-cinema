from src.models.entities import Filme
from src.repositories.filme_repository import FilmeRepository


class FilmeService:
    def __init__(self, repositorio_filmes: FilmeRepository) -> None:
        self.repositorio_filmes = repositorio_filmes

    def cadastrar_filme(self, titulo: str, duracao_minutos: int, genero: str, classificacao: str) -> Filme:
        self._validar_dados_filme(titulo, duracao_minutos, genero, classificacao)
        filme = Filme(
            codigo=0,  # será definido pelo banco
            titulo=titulo,
            duracao_minutos=duracao_minutos,
            genero=genero,
            classificacao=classificacao,
        )
        return self.repositorio_filmes.salvar(filme)

    def listar_filmes(self) -> list[Filme]:
        return self.repositorio_filmes.listar_todas()

    def _validar_dados_filme(self, titulo: str, duracao_minutos: int, genero: str, classificacao: str) -> None:
        if not titulo.strip():
            raise ValueError("O titulo do filme nao pode ser vazio.")
        if duracao_minutos <= 0:
            raise ValueError("A duracao deve ser maior que zero.")
        if not genero.strip():
            raise ValueError("O genero nao pode ser vazio.")
        if not classificacao.strip():
            raise ValueError("A classificacao nao pode ser vazia.")