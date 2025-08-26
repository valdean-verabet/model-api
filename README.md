# Model API — Arquitetura e Estrutura de Pastas

Este projeto serve como base para novos serviços utilizando **FastAPI** seguindo os princípios da Clean Architecture, pronto para Docker, DynamoDB e deploy na AWS.

## Tecnologias Principais

- **Python 3.11**
- **FastAPI** (framework web)
- **Uvicorn** (ASGI server)
- **Docker** (containerização)
- **DynamoDB** (banco NoSQL AWS)

## Como rodar localmente (dev)

1. Copie o arquivo `.env.example` para `.env` e ajuste as variáveis.
2. Suba os containers:

### Usando Makefile (Mac/Linux)

```sh
make dev
```

### Usando Docker Compose manualmente (Windows ou sem Make)

```sh
docker compose -f docker-compose.dev.yml up --build
```

3. Acesse a API em [http://localhost:8000/docs](http://localhost:8000/docs)

## Produção

- Use o `Dockerfile` (gunicorn + uvicorn worker)
- Configure variáveis de ambiente para AWS

## Estrutura de Pastas

- `app/api/` — **Rotas (Controllers):** Define os endpoints da API, organizando as rotas e controlando a entrada/saída de dados.
- `app/domain/` — **Modelos de Domínio:** Contém as entidades e regras de negócio puras, sem dependências externas.
- `app/usecases/` — **Casos de Uso:** Implementa a lógica de aplicação, orquestrando as regras de negócio e integrando com repositórios.
- `app/infra/` — **Infraestrutura:** Implementações concretas de integrações externas, como repositórios, clientes de banco, etc.
- `app/core/` — **Configurações e Middlewares:** Configurações globais, tratamento de erros, middlewares e utilitários centrais.
- `app/db/` — **Scripts de Banco:** Scripts para setup e inicialização do banco de dados (ex: criação de tabelas no DynamoDB).
- `app/tests/` — **Testes:** Testes automatizados da aplicação.

## Exemplos de Endpoints

- `/health-check` — Health check
- `/items` — CRUD de exemplo

## Como executar os testes

```sh
make tests
```

## Sobre o Makefile

O Makefile facilita comandos para desenvolvimento e deploy. Funciona nativamente em Mac e Linux. No Windows, use o comando manual do Docker Compose ou instale o utilitário `make` (ex: via Chocolatey ou WSL).

Principais comandos:

- `make dev` — Sobe o ambiente de desenvolvimento
- `make down` — Para e remove os containers
- `make restart` — Reinicia os containers

Os containers seguem o padrão de nome `example-project-api` e `example-project-dynamodb` para facilitar replicação e padronização.
