from src.database import abrir_conexao, initialize_database


def carregar_dados_iniciais() -> None:
    with abrir_conexao() as banco:
        quantidade_sessoes = banco.execute("SELECT COUNT(*) FROM sessoes").fetchone()[0]
        if quantidade_sessoes > 0:
            print("Carga ignorada: ja existem sessoes no banco.")
            return

        unidade = banco.execute(
            """
            INSERT INTO cinemas (nome, capacidade, endereco, cidade, estado)
            VALUES (?, ?, ?, ?, ?)
            """,
            ("Cine Centro", 120, "Av. Principal, 100", "Curitiba", "PR"),
        )
        filme = banco.execute(
            """
            INSERT INTO filmes (titulo, duracao_minutos, genero, classificacao)
            VALUES (?, ?, ?, ?)
            """,
            ("Horizonte Final", 110, "Aventura", "12 anos"),
        )
        banco.execute(
            """
            INSERT INTO sessoes (cinema_id, filme_id, sala, data_hora, publico)
            VALUES (?, ?, ?, ?, ?)
            """,
            (unidade.lastrowid, filme.lastrowid, "Sala 1", "2026-05-08 19:30", 0),
        )
        print("Dados iniciais carregados.")


def seed_database() -> None:
    carregar_dados_iniciais()


def main() -> None:
    initialize_database()
    carregar_dados_iniciais()


if __name__ == "__main__":
    main()
