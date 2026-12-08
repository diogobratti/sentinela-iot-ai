from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"mensagem": "Minha primeira API com FastAPI!"}

######################

produtos = [
    {"id": 1, "nome": "Notebook", "preco": 3500},
    {"id": 2, "nome": "Mouse", "preco": 100},
]


@app.get("/produtos")
def listar_produtos():
    return produtos


@app.get("/produtos/{produto_id}")
def buscar_produto(produto_id: int):
    for produto in produtos:
        if produto["id"] == produto_id:
            return produto

    return {"mensagem": "Produto não encontrado"}


@app.post("/produtos")
def cadastrar_produto(produto: dict):
    produtos.append(produto)

    return {
        "mensagem": "Produto cadastrado!",
        "produto": produto,
    }


@app.delete("/produtos/{produto_id}")
def excluir_produto(produto_id: int):
    for produto in produtos:
        if produto["id"] == produto_id:
            produtos.remove(produto)
            return {"mensagem": "Produto excluído!"}

    return {"mensagem": "Produto não encontrado"}