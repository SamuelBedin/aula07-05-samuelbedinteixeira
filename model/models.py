class Cinema:
    def __init__(self, nome: str, cidade: str, estado: str, capacidade: int,
                 endereco: str, id: int = None):
        self.id = id
        self.nome = nome
        self.cidade = cidade
        self.estado = estado
        self.capacidade = capacidade
        self.endereco = endereco

    def __str__(self):
        return f"[{self.id}] {self.nome} - {self.cidade}/{self.estado} (Cap: {self.capacidade})"


class Filme:
    def __init__(self, titulo: str, duracao_min: int, genero: str,
                 classificacao: str, sinopse: str = "", id: int = None):
        self.id = id
        self.titulo = titulo
        self.duracao_min = duracao_min
        self.genero = genero
        self.classificacao = classificacao
        self.sinopse = sinopse

    def __str__(self):
        return f"[{self.id}] {self.titulo} ({self.duracao_min} min | {self.genero} | {self.classificacao})"


class Sessao:
    def __init__(self, cinema_id: int, filme_id: int, data: str,
                 horario: str, sala: int, id: int = None):
        self.id = id
        self.cinema_id = cinema_id
        self.filme_id = filme_id
        self.data = data
        self.horario = horario
        self.sala = sala

    def __str__(self):
        return f"[{self.id}] Sala {self.sala} | {self.data} {self.horario}"


class RegistroPublico:
    def __init__(self, sessao_id: int, data: str, publico: int, id: int = None):
        self.id = id
        self.sessao_id = sessao_id
        self.data = data
        self.publico = publico
