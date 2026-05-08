import sqlite3

DB_PATH = "cinema.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    _criar_tabelas(conn)
    return conn

def _criar_tabelas(conn):
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS cinemas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cidade TEXT NOT NULL,
            estado TEXT NOT NULL,
            capacidade INTEGER NOT NULL,
            endereco TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS filmes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            duracao_min INTEGER NOT NULL,
            genero TEXT NOT NULL,
            classificacao TEXT NOT NULL,
            sinopse TEXT
        );

        CREATE TABLE IF NOT EXISTS pessoas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS filme_pessoa (
            filme_id INTEGER NOT NULL,
            pessoa_id INTEGER NOT NULL,
            papel TEXT NOT NULL,
            PRIMARY KEY (filme_id, pessoa_id, papel),
            FOREIGN KEY (filme_id) REFERENCES filmes(id),
            FOREIGN KEY (pessoa_id) REFERENCES pessoas(id)
        );

        CREATE TABLE IF NOT EXISTS sessoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cinema_id INTEGER NOT NULL,
            filme_id INTEGER NOT NULL,
            data TEXT NOT NULL,
            horario TEXT NOT NULL,
            sala INTEGER NOT NULL,
            FOREIGN KEY (cinema_id) REFERENCES cinemas(id),
            FOREIGN KEY (filme_id) REFERENCES filmes(id)
        );

        CREATE TABLE IF NOT EXISTS registro_publico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sessao_id INTEGER NOT NULL,
            data TEXT NOT NULL,
            publico INTEGER NOT NULL,
            FOREIGN KEY (sessao_id) REFERENCES sessoes(id)
        );
    """)
