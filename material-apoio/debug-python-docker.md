# Debug de Python executado no Docker

Este guia mostra como depurar a API Python dentro do container Docker usando o Visual Studio Code e o `debugpy`.

No `docker-compose.yml`, o serviço `api` monta `backend/api/app` em `/code` e publica a porta `8000`. O depurador usará a porta `5678`.

## 1. Instale o debugpy

Adicione `debugpy` ao arquivo `backend/api/requirements.txt`:

```text
debugpy
```

## 2. Configure o Docker Compose

No serviço `api` do `docker-compose.yml`, adicione a porta do depurador e configure o comando para iniciar a aplicação sob o `debugpy`:

```yaml
  api:
    # Mantenha as demais configurações existentes do serviço.
    ports:
      - "${API_PORT:-8000}:8000"
      - "127.0.0.1:5678:5678"
    command:
      [
        "python",
        "-m",
        "debugpy",
        "--listen",
        "0.0.0.0:5678",
        "-m",
        "fastapi",
        "dev",
        "exemplo.py",
        "--host",
        "0.0.0.0",
        "--port",
        "8000"
      ]
```

Mantenha as demais configurações do serviço, incluindo volumes e dependências. `--wait-for-client` faz a aplicação aguardar a conexão do VS Code antes de iniciar. A porta `5678` fica publicada apenas na máquina local.

Se o comando de inicialização ou o arquivo principal da API for diferente, ajuste os argumentos após `-m fastapi` para corresponder ao projeto.

## 3. Configure o VS Code

Crie o arquivo `.vscode/launch.json` na raiz do projeto:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Conectar ao Python no Docker",
      "type": "debugpy",
      "request": "attach",
      "connect": {
        "host": "127.0.0.1",
        "port": 5678
      },
      "pathMappings": [
        {
          "localRoot": "${workspaceFolder}/backend/api/app",
          "remoteRoot": "/code"
        }
      ]
    }
  ]
}
```

O `pathMappings` associa os arquivos locais aos arquivos dentro do container. O caminho local corresponde ao volume `./backend/api/app:/code` definido no Compose.

## 4. Inicie a aplicação e conecte o depurador

No terminal, inicie ou reconstrua o serviço:

```bash
docker compose up --build api
```

No VS Code:

1. Abra um arquivo Python da API e marque um breakpoint clicando ao lado do número da linha.
2. Abra **Executar e Depurar**.
3. Selecione **Conectar ao Python no Docker** e inicie a depuração.
4. Envie uma requisição à API para atingir o breakpoint.

Quando a aplicação estiver iniciada, a documentação do FastAPI pode ser acessada em `http://localhost:8000/docs`.

## 5. Consulte os logs e encerre a sessão

Para acompanhar os logs do serviço:

```bash
docker compose logs -f api
```

Para parar os containers, use `Ctrl+C` no terminal ou execute:

```bash
docker compose down
```

Para voltar à execução normal, remova o comando de depuração e o mapeamento da porta `5678` do serviço `api`. O pacote `debugpy` não é necessário para executar a aplicação sem depuração.

## Problemas comuns

- **O VS Code não conecta:** confirme que o serviço está rodando e que a porta `5678` foi mapeada.
- **O breakpoint não é atingido:** verifique se `localRoot` aponta para a pasta local montada em `/code` e se o arquivo aberto é o mesmo carregado pela aplicação.
- **A aplicação não inicia:** confira o comando, o nome do arquivo da API e os logs com `docker compose logs -f api`.
- **A API não responde antes da conexão:** isso é esperado com `--wait-for-client`; conecte o depurador no VS Code para liberar a inicialização.
