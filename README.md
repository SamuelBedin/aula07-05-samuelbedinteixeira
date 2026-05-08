# Sistema de Rede de Cinemas

Projeto desenvolvido para a disciplina de Engenharia de Software. A ideia é simular um sistema real de gestão de uma rede de cinemas, cobrindo desde o cadastro de filmes e sessões até o registro de público e relatórios.

---

## Como rodar

Precisa ter Python 3.8 ou superior instalado.

```bash
cd aula max
python main.py
```

O banco de dados é criado automaticamente na primeira vez que você rodar. Não precisa instalar nada além do Python.

---

## O que o sistema faz

- Cadastrar e listar cinemas
- Cadastrar e listar filmes
- Criar sessões vinculando cinema, filme, data, horário e sala
- Registrar o público de cada sessão
- Ver o total de público por filme e por cinema

---

## Estrutura de pastas

```
cinema/
├── main.py
├── model/
│   └── models.py
├── view/
│   └── views.py
├── controller/
│   └── controllers.py
├── service/
│   └── services.py
├── repository/
│   └── repositories.py
├── db/
│   └── database.py
├── diagramas/
│   ├── casos_de_uso.puml
│   ├── classes.puml
│   ├── atividade_sessao.puml
│   ├── atividade_publico.puml
│   ├── sequencia_sessao.puml
│   └── sequencia_publico.puml
└── REQUISITOS.md
```

---

## Arquitetura

Seguimos o padrão MVC com Service e Repository, que foi o que vimos em aula. Cada camada tem uma responsabilidade bem definida:

- **View** — só cuida da interface com o usuário (menus, inputs, prints)
- **Controller** — recebe o que a view manda e chama o service certo
- **Service** — é onde ficam as regras de negócio e as validações
- **Repository** — faz as queries no banco, nada mais
- **Model** — as classes que representam as entidades do domínio

O banco é SQLite e o arquivo `cinema.db` fica na raiz do projeto.

---

## Algumas regras que implementamos

- Não deixa cadastrar duas sessões na mesma sala, data e horário
- Avisa se o público registrado ultrapassar a capacidade do cinema
- Valida campos obrigatórios antes de salvar qualquer coisa
- Sessão só pode ser criada se o cinema e o filme já existirem

---

## Diagramas

Os arquivos `.puml` ficam na pasta `diagramas/`. Para abrir, use o [PlantUML online](https://www.plantuml.com/plantuml/uml/) ou a extensão do PlantUML no VS Code.

| Arquivo | O que mostra |
|---|---|
| `casos_de_uso.puml` | Atores e casos de uso do sistema |
| `classes.puml` | Entidades e relacionamentos |
| `atividade_sessao.puml` | Fluxo de cadastro de sessão |
| `atividade_publico.puml` | Fluxo de registro de público |
| `sequencia_sessao.puml` | Sequência entre as camadas ao cadastrar sessão |
| `sequencia_publico.puml` | Sequência entre as camadas ao registrar público |

---

## Observações

O projeto foi feito com foco em clareza e organização, priorizando a separação de responsabilidades entre as camadas. Qualquer dúvida, os requisitos e regras de negócio estão detalhados no `REQUISITOS.md`.
