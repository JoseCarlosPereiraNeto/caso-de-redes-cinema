from src.controllers.filme_controller import FilmeController
from src.database import initialize_database
from src.repositories.filme_repository import FilmeRepository
from src.services.filme_service import FilmeService
from src.views.filme_view import FilmeView


def montar_aplicacao() -> FilmeView:
    repositorio_filmes = FilmeRepository()
    servico_filme = FilmeService(repositorio_filmes)
    controlador_filme = FilmeController(servico_filme)
    return FilmeView(controlador_filme)


def build_app() -> FilmeView:
    return montar_aplicacao()


def main() -> None:
    initialize_database()
    tela = montar_aplicacao()
    tela.exibir_menu()


if __name__ == "__main__":
    main()
