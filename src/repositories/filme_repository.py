from src.database import abrir_conexao
from src.models.entities import Filme


class FilmeRepository:
    def obter_por_codigo(self, codigo_filme: int) -> Filme | None:
        with abrir_conexao() as banco:
            registro = banco.execute(
                "SELECT * FROM filmes WHERE id = ?",
                (codigo_filme,),
            ).fetchone()

        if registro is None:
            return None

        return Filme(
            codigo=registro["id"],
            titulo=registro["titulo"],
            duracao_minutos=registro["duracao_minutos"],
            genero=registro["genero"],
            classificacao=registro["classificacao"],
        )

    def listar_todas(self) -> list[Filme]:
        with abrir_conexao() as banco:
            registros = banco.execute(
                "SELECT * FROM filmes ORDER BY titulo"
            ).fetchall()

        return [self._montar_filme(registro) for registro in registros]

    def salvar(self, filme: Filme) -> Filme:
        with abrir_conexao() as banco:
            cursor = banco.execute(
                "INSERT INTO filmes (titulo, duracao_minutos, genero, classificacao) VALUES (?, ?, ?, ?)",
                (filme.titulo, filme.duracao_minutos, filme.genero, filme.classificacao),
            )
            filme_codigo = cursor.lastrowid

        return Filme(
            codigo=filme_codigo,
            titulo=filme.titulo,
            duracao_minutos=filme.duracao_minutos,
            genero=filme.genero,
            classificacao=filme.classificacao,
        )

    def _montar_filme(self, registro) -> Filme:
        return Filme(
            codigo=registro["id"],
            titulo=registro["titulo"],
            duracao_minutos=registro["duracao_minutos"],
            genero=registro["genero"],
            classificacao=registro["classificacao"],
        )