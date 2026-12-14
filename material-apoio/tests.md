# Rodando os testes

## Comando
docker compose run --rm --no-deps api python -m pytest -p no:cacheprovider tests

## Explicação
--rm: remove o container temporário após o comando terminar. Não remove a imagem nem os volumes.
--no-deps: não inicia os serviços dos quais a API depende, como PostgreSQL e Redis. Faz sentido se os testes não precisarem deles.
-p no:cacheprovider: desativa o plugin de cache do pytest, evitando a criação de .pytest_cache.
O restante executa o pytest no serviço api, procurando testes na pasta tests.