# Executando a API
No terminal, execute:


bash
fastapi dev main.py

# Documentação automática
Uma das funcionalidades mais interessantes do FastAPI é a geração automática da documentação.

Acesse:

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc

O FastAPI gera essas interfaces automaticamente.


Com o Swagger UI, você consegue:

Visualizar as rotas disponíveis.
Conhecer os parâmetros necessários.
Visualizar os formatos de resposta.
Executar requisições diretamente pelo navegador.
Isso facilita muito o desenvolvimento e os testes de APIs.

# O que estudar

Ordem	Conteúdo	Objetivo
1	Rotas e métodos HTTP	Criar endpoints
2	Pydantic	Validar dados
3	Path e Query Parameters	Receber parâmetros
4	HTTPException	Tratar erros
5	SQLAlchemy	Trabalhar com bancos de dados
6	Dependency Injection	Reutilizar dependências
7	Autenticação JWT	Proteger endpoints
8	Pytest	Testar APIs
9	Docker	Containerizar aplicações
10	Deploy	Publicar sua API
Documentação oficial
FastAPI – Documentação oficial https://fastapi.tiangolo.com/
Pydantic https://docs.pydantic.dev/latest/
Uvicorn https://www.uvicorn.org/
Minha sugestão: depois de aprender o básico, desenvolva uma API REST completa de cadastro de usuários e produtos, utilizando FastAPI, PostgreSQL, SQLAlchemy, Pytest e Ruff.

Esse projeto permitirá colocar em prática praticamente todos os conceitos que estudamos até agora.