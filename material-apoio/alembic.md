com o serviço api rodando, execute na raiz do projeto:


docker compose run --rm --no-deps \
  --user "$(id -u):$(id -g)" \
  api alembic revision --autogenerate -m "create todos"


Confira o arquivo criado em backend/api/migrations/versions/ para verificar se ele contém as operações esperadas. Se estiver correto, aplique:


docker compose exec api alembic upgrade head


O sqlalchemy.url de exemplo no alembic.ini não será usado por esse env.py; a conexão vem de app.database.