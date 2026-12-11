# Instalar Ruff
pip install ruff

# Analisar código
docker compose exec --user "$(id -u):$(id -g)" api ruff check --no-cache .

# Corrigir problemas automaticamente
docker compose exec --user "$(id -u):$(id -g)" api ruff check --no-cache app --fix

# Formatar código
docker compose exec --user "$(id -u):$(id -g)" api ruff format --no-cache app

# Por que no-cache?
O Ruff tenta criar o cache em /code, mas o container executa como usuário app, sem permissão de escrita nesse diretório.

# Por que --user?
O container executa como usuário app, que não tem permissão para alterar os arquivos montados do seu computador.
Isso altera apenas o usuário desse comando, não o da aplicação. Seu usuário no host precisa ter permissão de escrita nos arquivos.