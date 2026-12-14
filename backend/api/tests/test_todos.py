import pytest


def test_lista_vazia(client):
    response = client.get("/todos")
    assert response.status_code == 200
    assert response.json() == []

def test_criar_e_listar_tarefa(client):
    # Criar nova tarefa
    response = client.post("/todos", json={"title": "Nova Tarefa"})
    assert response.status_code == 201
    tarefa = response.json()
    assert tarefa["title"] == "Nova Tarefa"
    assert isinstance(tarefa["id"], int)
    # Listar tarefas e verificar se a nova tarefa está presente
    response = client.get("/todos")
    assert response.status_code == 200
    tarefas = response.json()
    assert any(t["id"] == tarefa["id"] and t["title"] == "Nova Tarefa" for t in tarefas)
    # Verificar se é a única tarefa presente
    assert tarefas == [tarefa]

@pytest.mark.parametrize("titulo", ["", "a" * 256])
def test_rejeitar_titulo_invalido(client, titulo):
    response = client.post("/todos", json={"title": titulo})
    assert response.status_code == 422

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
