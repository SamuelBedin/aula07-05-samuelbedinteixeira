class CinemaView:

    def mostrar_menu(self):
        print("\n=== CINEMAS ===")
        print("1 - Cadastrar Cinema")
        print("2 - Listar Cinemas")
        print("0 - Voltar")

    def obter_dados_cinema(self):
        print("\n--- Cadastro de Cinema ---")
        return {
            "nome": input("Nome do cinema: "),
            "cidade": input("Cidade: "),
            "estado": input("Estado (UF): "),
            "capacidade": int(input("Capacidade: ")),
            "endereco": input("Endereço: "),
        }

    def mostrar_cinemas(self, cinemas):
        print("\n=== LISTA DE CINEMAS ===")
        if not cinemas:
            print("Nenhum cinema cadastrado.")
        for c in cinemas:
            print(c)

    def mostrar_mensagem(self, msg):
        print(msg)


class FilmeView:

    def mostrar_menu(self):
        print("\n=== FILMES ===")
        print("1 - Cadastrar Filme")
        print("2 - Listar Filmes")
        print("0 - Voltar")

    def obter_dados_filme(self):
        print("\n--- Cadastro de Filme ---")
        return {
            "titulo": input("Título: "),
            "duracao_min": int(input("Duração (minutos): ")),
            "genero": input("Gênero: "),
            "classificacao": input("Classificação (ex: Livre, 12, 16): "),
            "sinopse": input("Sinopse (opcional): "),
        }

    def mostrar_filmes(self, filmes):
        print("\n=== FILMES EM CARTAZ ===")
        if not filmes:
            print("Nenhum filme cadastrado.")
        for f in filmes:
            print(f)
            if f.sinopse:
                print(f"   Sinopse: {f.sinopse}")

    def mostrar_mensagem(self, msg):
        print(msg)


class SessaoView:

    def mostrar_menu(self):
        print("\n=== SESSÕES ===")
        print("1 - Cadastrar Sessão")
        print("2 - Listar Sessões")
        print("0 - Voltar")

    def obter_dados_sessao(self):
        print("\n--- Cadastro de Sessão ---")
        return {
            "cinema_id": int(input("ID do Cinema: ")),
            "filme_id": int(input("ID do Filme: ")),
            "data": input("Data (AAAA-MM-DD): "),
            "horario": input("Horário (HH:MM): "),
            "sala": int(input("Número da sala: ")),
        }

    def mostrar_sessoes(self, sessoes):
        print("\n=== SESSÕES CADASTRADAS ===")
        if not sessoes:
            print("Nenhuma sessão cadastrada.")
        for s in sessoes:
            print(f"[{s.id}] {s.nome_cinema} | {s.titulo_filme} | Sala {s.sala} | {s.data} {s.horario}")

    def mostrar_mensagem(self, msg):
        print(msg)


class RegistroPublicoView:

    def mostrar_menu(self):
        print("\n=== PÚBLICO ===")
        print("1 - Registrar Público de Sessão")
        print("2 - Relatório por Filme")
        print("3 - Relatório por Cinema")
        print("0 - Voltar")

    def obter_dados_registro(self):
        print("\n--- Registrar Público ---")
        sessao_id = int(input("ID da Sessão: "))
        publico = int(input("Quantidade de público: "))
        return sessao_id, publico

    def obter_id(self, msg):
        return int(input(msg))

    def mostrar_mensagem(self, msg):
        print(msg)


class MenuPrincipalView:

    def mostrar_menu(self):
        print("\n" + "="*40)
        print("   SISTEMA DE GESTÃO DE REDE DE CINEMAS")
        print("="*40)
        print("1 - Cinemas")
        print("2 - Filmes")
        print("3 - Sessões")
        print("4 - Público")
        print("0 - Sair")
        print("="*40)

    def mostrar_mensagem(self, msg):
        print(msg)
