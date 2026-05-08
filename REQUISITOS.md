# Requisitos e Regras de Negócio — Sistema de Rede de Cinemas

## Requisitos Funcionais

| ID  | Requisito |
|-----|-----------|
| RF01 | Cadastrar cinemas com nome, cidade, estado, capacidade e endereço |
| RF02 | Cadastrar filmes com título, duração, gênero, classificação e sinopse |
| RF03 | Cadastrar sessões associando cinema, filme, data, horário e sala |
| RF04 | Registrar o público diário de cada sessão |
| RF05 | Listar filmes em cartaz por cinema |
| RF06 | Consultar informações de elenco e diretor de um filme |
| RF07 | Totalizar público por sessão |
| RF08 | Totalizar público por filme (soma de todas as sessões) |
| RF09 | Totalizar público por cinema (soma de todas as sessões do cinema) |

## Regras de Negócio

| ID  | Regra |
|-----|-------|
| RN01 | Não é permitido cadastrar duas sessões na mesma sala, data e horário no mesmo cinema |
| RN02 | A duração do filme deve ser maior que zero |
| RN03 | A capacidade do cinema deve ser maior que zero |
| RN04 | O público registrado não pode ser negativo |
| RN05 | Um aviso deve ser exibido quando o público registrado exceder a capacidade do cinema |
| RN06 | Todo campo obrigatório (nome, cidade, estado, título, gênero, classificação, endereço) deve ser preenchido |
| RN07 | Uma sessão só pode ser cadastrada para cinemas e filmes já existentes no sistema |
