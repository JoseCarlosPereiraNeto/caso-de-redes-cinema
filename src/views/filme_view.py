from src.controllers.filme_controller import FilmeController


class FilmeView:
    def __init__(self, controlador: FilmeController) -> None:
        self.controlador = controlador

    def exibir_menu(self) -> None:
        while True:
            print("\nControle da Rede de Cinemas - Filmes")
            print("1 - Ver filmes cadastrados")
            print("2 - Cadastrar novo filme")
            print("0 - Encerrar")

            escolha_menu = input("Opcao: ").strip()

            if escolha_menu == "1":
                self._mostrar_filmes()
            elif escolha_menu == "2":
                self._cadastrar_filme()
            elif escolha_menu == "0":
                print("Sistema encerrado.")
                return
            else:
                print("Opcao invalida.")

    def _mostrar_filmes(self) -> None:
        lista_filmes = self.controlador.listar_filmes()
        if not lista_filmes:
            print("Nao existem filmes cadastrados.")
            return

        for item in lista_filmes:
            print(
                f"#{item.codigo} | {item.titulo} | {item.duracao_minutos} min | {item.genero} | {item.classificacao}"
            )

    def _cadastrar_filme(self) -> None:
        try:
            titulo = input("Titulo do filme: ").strip()
            duracao_minutos = int(input("Duracao em minutos: "))
            genero = input("Genero: ").strip()
            classificacao = input("Classificacao: ").strip()
            filme = self.controlador.cadastrar_filme(titulo, duracao_minutos, genero, classificacao)
        except ValueError as erro:
            print(f"Erro: {erro}")
            return

        print(f"Filme cadastrado com sucesso. Codigo: {filme.codigo}")