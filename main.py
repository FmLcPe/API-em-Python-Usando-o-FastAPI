from fastapi import FastAPI

# Cria a aplicação FastAPI
app = FastAPI()

# Base de dados simulada (em memória)
vendas = {
    1: {"item": "lata", "preco_unitario": 4, "quantidade": 5},
    2: {"item": "garrafa 2l", "preco_unitario": 15, "quantidade": 5},
    3: {"item": "garrafa 5l", "preco_unitario": 45, "quantidade": 5},
    4: {"item": "mini lata", "preco_unitario": 24, "quantidade": 5},
}

# Rota principal (home)
@app.get("/")
def home():
    return {"Vendas": len(vendas)}

# Rota para buscar uma venda pelo ID
@app.get("/vendas/{id_venda}")
def pegar_venda(id_venda: int):
    if id_venda in vendas:
        return vendas[id_venda]
    else:
        return {"Erro": "ID Venda inexistente"}
