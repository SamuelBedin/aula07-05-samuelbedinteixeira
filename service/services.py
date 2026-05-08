from datetime import date
from model.models import Cinema, Filme, Sessao, RegistroPublico
from repository.repositories import (
    CinemaRepository, FilmeRepository,
    SessaoRepository, RegistroPublicoRepository
)


class CinemaService:

    def __init__(self):
        self.repo = CinemaRepository()

    def cadastrar(self, nome, cidade, estado, capacidade, endereco):
        if not nome or not cidade or not estado or not endereco:
            raise ValueError("Todos os campos são obrigatórios.")
        if capacidade <= 0:
            raise ValueError("Capacidade deve ser maior que zero.")
        cinema = Cinema(nome, cidade, estado, capacidade, endereco)
        return self.repo.salvar(cinema)

    def listar(self):
        return self.repo.listar()

    def buscar_por_id(self, id):
        return self.repo.buscar_por_id(id)


class FilmeService:

    def __init__(self):
        self.repo = FilmeRepository()

    def cadastrar(self, titulo, duracao_min, genero, classificacao, sinopse=""):
        if not titulo or not genero or not classificacao:
            raise ValueError("Título, gênero e classificação são obrigatórios.")
        if duracao_min <= 0:
            raise ValueError("Duração deve ser maior que zero.")
        filme = Filme(titulo, duracao_min, genero, classificacao, sinopse)
        return self.repo.salvar(filme)

    def listar(self):
        return self.repo.listar()

    def buscar_por_id(self, id):
        return self.repo.buscar_por_id(id)


class SessaoService:

    def __init__(self):
        self.repo = SessaoRepository()
        self.cinema_repo = CinemaRepository()
        self.filme_repo = FilmeRepository()

    def criar_sessao(self, cinema_id, filme_id, data, horario, sala):
        cinema = self.cinema_repo.buscar_por_id(cinema_id)
        if not cinema:
            raise ValueError("Cinema não encontrado.")
        filme = self.filme_repo.buscar_por_id(filme_id)
        if not filme:
            raise ValueError("Filme não encontrado.")
        if self.repo.verificar_conflito(cinema_id, sala, data, horario):
            raise ValueError("Já existe uma sessão nessa sala, data e horário.")
        sessao = Sessao(cinema_id, filme_id, data, horario, sala)
        return self.repo.salvar(sessao)

    def listar_por_cinema(self, cinema_id):
        return self.repo.listar_por_cinema(cinema_id)

    def listar_todas(self):
        return self.repo.listar_todas()


class RegistroPublicoService:

    def __init__(self):
        self.repo = RegistroPublicoRepository()
        self.sessao_repo = SessaoRepository()
        self.cinema_repo = CinemaRepository()

    def registrar(self, sessao_id, publico):
        sessoes = self.sessao_repo.listar_todas()
        sessao = next((s for s in sessoes if s.id == sessao_id), None)
        if not sessao:
            raise ValueError("Sessão não encontrada.")
        if publico < 0:
            raise ValueError("Público não pode ser negativo.")
        cinema = self.cinema_repo.buscar_por_id(sessao.cinema_id)
        aviso = None
        if cinema and publico > cinema.capacidade:
            aviso = f"⚠ Atenção: público ({publico}) excede a capacidade do cinema ({cinema.capacidade})."
        hoje = date.today().isoformat()
        registro = RegistroPublico(sessao_id, hoje, publico)
        self.repo.salvar(registro)
        total = self.repo.total_por_sessao(sessao_id)
        return total, aviso

    def total_por_sessao(self, sessao_id):
        return self.repo.total_por_sessao(sessao_id)

    def total_por_filme(self, filme_id):
        return self.repo.total_por_filme(filme_id)

    def total_por_cinema(self, cinema_id):
        return self.repo.total_por_cinema(cinema_id)
