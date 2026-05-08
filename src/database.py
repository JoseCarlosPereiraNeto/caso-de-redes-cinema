import sqlite3
from pathlib import Path


CAMINHO_BANCO = Path(__file__).resolve().parent.parent / "cinema.db"


def abrir_conexao() -> sqlite3.Connection:
    banco = sqlite3.connect(CAMINHO_BANCO)
    banco.row_factory = sqlite3.Row
    banco.execute("PRAGMA foreign_keys = ON")
    return banco


def initialize_database() -> None:
    with abrir_conexao() as banco:
        banco.executescript(
            """
            CREATE TABLE IF NOT EXISTS cinemas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                capacidade INTEGER NOT NULL,
                endereco TEXT NOT NULL,
                cidade TEXT NOT NULL,
                estado TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS filmes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                duracao_minutos INTEGER NOT NULL,
                genero TEXT NOT NULL,
                classificacao TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS sessoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cinema_id INTEGER NOT NULL,
                filme_id INTEGER NOT NULL,
                sala TEXT NOT NULL,
                data_hora TEXT NOT NULL,
                publico INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY (cinema_id) REFERENCES cinemas(id),
                FOREIGN KEY (filme_id) REFERENCES filmes(id)
            );
            """
        )


def get_connection() -> sqlite3.Connection:
    return abrir_conexao()
