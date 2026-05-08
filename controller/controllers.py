from service.services import (
    CinemaService, FilmeService, SessaoService, RegistroPublicoService
)


class CinemaController:

    def __init__(self, view):
        self.service = CinemaService()
        self.view = view

    def cadastrar(self):
        dados = self.view.obter_dados_cinema()
        try:
            cinema = self.service.cadastrar(**dados)
            self.view.mostrar_mensagem(f"✔ Cinema '{cinema.nome}' cadastrado com sucesso! (ID: {cinema.id})")
        except ValueError as e:
            self.view.mostrar_mensagem(f"✗ Erro: {e}")

    def listar(self):
        cinemas = self.service.listar()
        self.view.mostrar_cinemas(cinemas)


class FilmeController:

    def __init__(self, view):
        self.service = FilmeService()
        self.view = view

    def cadastrar(self):
        dados = self.view.obter_dados_filme()
        try:
            filme = self.service.cadastrar(**dados)
            self.view.mostrar_mensagem(f"✔ Filme '{filme.titulo}' cadastrado com sucesso! (ID: {filme.id})")
        except ValueError as e:
            self.view.mostrar_mensagem(f"✗ Erro: {e}")

    def listar(self):
        filmes = self.service.listar()
        self.view.mostrar_filmes(filmes)


class SessaoController:

    def __init__(self, view):
        self.service = SessaoService()
        self.view = view

    def cadastrar(self):
        dados = self.view.obter_dados_sessao()
        try:
            sessao = self.service.criar_sessao(**dados)
            self.view.mostrar_mensagem(f"✔ Sessão cadastrada com sucesso! (ID: {sessao.id})")
        except ValueError as e:
            self.view.mostrar_mensagem(f"✗ Erro: {e}")

    def listar(self):
        sessoes = self.service.listar_todas()
        self.view.mostrar_sessoes(sessoes)


class RegistroPublicoController:

    def __init__(self, view):
        self.service = RegistroPublicoService()
        self.filme_service = FilmeService()
        self.cinema_service = CinemaService()
        self.view = view

    def registrar(self):
        sessao_id, publico = self.view.obter_dados_registro()
        try:
            total, aviso = self.service.registrar(sessao_id, publico)
            if aviso:
                self.view.mostrar_mensagem(aviso)
            self.view.mostrar_mensagem(f"✔ Público registrado! Total acumulado na sessão: {total} pessoas.")
        except ValueError as e:
            self.view.mostrar_mensagem(f"✗ Erro: {e}")

    def relatorio_filme(self):
        filme_id = self.view.obter_id("Digite o ID do Filme: ")
        filmes = self.filme_service.listar()
        filme = next((f for f in filmes if f.id == filme_id), None)
        if not filme:
            self.view.mostrar_mensagem("Filme não encontrado.")
            return
        total = self.service.total_por_filme(filme_id)
        self.view.mostrar_mensagem(f"📊 Total de público para '{filme.titulo}': {total} pessoas.")

    def relatorio_cinema(self):
        cinema_id = self.view.obter_id("Digite o ID do Cinema: ")
        cinemas = self.cinema_service.listar()
        cinema = next((c for c in cinemas if c.id == cinema_id), None)
        if not cinema:
            self.view.mostrar_mensagem("Cinema não encontrado.")
            return
        total = self.service.total_por_cinema(cinema_id)
        self.view.mostrar_mensagem(f"📊 Total de público para o cinema '{cinema.nome}': {total} pessoas.")
