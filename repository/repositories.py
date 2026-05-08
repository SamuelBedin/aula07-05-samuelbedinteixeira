from db.database import get_connection
from model.models import Cinema, Filme, Sessao, RegistroPublico


class CinemaRepository:

    def salvar(self, cinema: Cinema):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO cinemas (nome, cidade, estado, capacidade, endereco) VALUES (?,?,?,?,?)",
            (cinema.nome, cinema.cidade, cinema.estado, cinema.capacidade, cinema.endereco)
        )
        conn.commit()
        cinema.id = cursor.lastrowid
        conn.close()
        return cinema

    def listar(self):
        conn = get_connection()
        cursor = conn.execute("SELECT * FROM cinemas")
        rows = cursor.fetchall()
        conn.close()
        return [Cinema(r["nome"], r["cidade"], r["estado"], r["capacidade"],
                       r["endereco"], r["id"]) for r in rows]

    def buscar_por_id(self, id: int):
        conn = get_connection()
        cursor = conn.execute("SELECT * FROM cinemas WHERE id = ?", (id,))
        r = cursor.fetchone()
        conn.close()
        if r:
            return Cinema(r["nome"], r["cidade"], r["estado"], r["capacidade"],
                          r["endereco"], r["id"])
        return None


class FilmeRepository:

    def salvar(self, filme: Filme):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO filmes (titulo, duracao_min, genero, classificacao, sinopse) VALUES (?,?,?,?,?)",
            (filme.titulo, filme.duracao_min, filme.genero, filme.classificacao, filme.sinopse)
        )
        conn.commit()
        filme.id = cursor.lastrowid
        conn.close()
        return filme

    def listar(self):
        conn = get_connection()
        cursor = conn.execute("SELECT * FROM filmes")
        rows = cursor.fetchall()
        conn.close()
        return [Filme(r["titulo"], r["duracao_min"], r["genero"],
                      r["classificacao"], r["sinopse"], r["id"]) for r in rows]

    def buscar_por_id(self, id: int):
        conn = get_connection()
        cursor = conn.execute("SELECT * FROM filmes WHERE id = ?", (id,))
        r = cursor.fetchone()
        conn.close()
        if r:
            return Filme(r["titulo"], r["duracao_min"], r["genero"],
                         r["classificacao"], r["sinopse"], r["id"])
        return None


class SessaoRepository:

    def salvar(self, sessao: Sessao):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO sessoes (cinema_id, filme_id, data, horario, sala) VALUES (?,?,?,?,?)",
            (sessao.cinema_id, sessao.filme_id, sessao.data, sessao.horario, sessao.sala)
        )
        conn.commit()
        sessao.id = cursor.lastrowid
        conn.close()
        return sessao

    def listar_por_cinema(self, cinema_id: int):
        conn = get_connection()
        cursor = conn.execute("""
            SELECT s.*, f.titulo as titulo_filme
            FROM sessoes s
            JOIN filmes f ON f.id = s.filme_id
            WHERE s.cinema_id = ?
            ORDER BY s.data, s.horario
        """, (cinema_id,))
        rows = cursor.fetchall()
        conn.close()
        result = []
        for r in rows:
            s = Sessao(r["cinema_id"], r["filme_id"], r["data"],
                       r["horario"], r["sala"], r["id"])
            s.titulo_filme = r["titulo_filme"]
            result.append(s)
        return result

    def verificar_conflito(self, cinema_id: int, sala: int, data: str, horario: str, sessao_id: int = None) -> bool:
        conn = get_connection()
        query = """
            SELECT COUNT(*) as cnt FROM sessoes
            WHERE cinema_id = ? AND sala = ? AND data = ? AND horario = ?
        """
        params = [cinema_id, sala, data, horario]
        if sessao_id:
            query += " AND id != ?"
            params.append(sessao_id)
        cursor = conn.execute(query, params)
        r = cursor.fetchone()
        conn.close()
        return r["cnt"] > 0

    def listar_todas(self):
        conn = get_connection()
        cursor = conn.execute("""
            SELECT s.*, f.titulo as titulo_filme, c.nome as nome_cinema
            FROM sessoes s
            JOIN filmes f ON f.id = s.filme_id
            JOIN cinemas c ON c.id = s.cinema_id
            ORDER BY s.data, s.horario
        """)
        rows = cursor.fetchall()
        conn.close()
        result = []
        for r in rows:
            s = Sessao(r["cinema_id"], r["filme_id"], r["data"],
                       r["horario"], r["sala"], r["id"])
            s.titulo_filme = r["titulo_filme"]
            s.nome_cinema = r["nome_cinema"]
            result.append(s)
        return result


class RegistroPublicoRepository:

    def salvar(self, registro: RegistroPublico):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO registro_publico (sessao_id, data, publico) VALUES (?,?,?)",
            (registro.sessao_id, registro.data, registro.publico)
        )
        conn.commit()
        registro.id = cursor.lastrowid
        conn.close()
        return registro

    def total_por_sessao(self, sessao_id: int) -> int:
        conn = get_connection()
        cursor = conn.execute(
            "SELECT COALESCE(SUM(publico), 0) as total FROM registro_publico WHERE sessao_id = ?",
            (sessao_id,)
        )
        r = cursor.fetchone()
        conn.close()
        return r["total"]

    def total_por_filme(self, filme_id: int) -> int:
        conn = get_connection()
        cursor = conn.execute("""
            SELECT COALESCE(SUM(rp.publico), 0) as total
            FROM registro_publico rp
            JOIN sessoes s ON s.id = rp.sessao_id
            WHERE s.filme_id = ?
        """, (filme_id,))
        r = cursor.fetchone()
        conn.close()
        return r["total"]

    def total_por_cinema(self, cinema_id: int) -> int:
        conn = get_connection()
        cursor = conn.execute("""
            SELECT COALESCE(SUM(rp.publico), 0) as total
            FROM registro_publico rp
            JOIN sessoes s ON s.id = rp.sessao_id
            WHERE s.cinema_id = ?
        """, (cinema_id,))
        r = cursor.fetchone()
        conn.close()
        return r["total"]
