from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import redis
import json
import os
import asyncio

# Configuração do Redis
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

app = FastAPI(title="API de Livros com Redis")

# Modelo de livro
class Livro(BaseModel):
    id: int
    titulo: str
    autor: str

# Lista em memória como "banco de dados"
livros_db = []

# Função para salvar livros no Redis (cache)
async def salvar_livros_redis():
    await asyncio.to_thread(r.set, "livros", json.dumps([livro.dict() for livro in livros_db]), ex=60)
    # TTL de 60 segundos

# Função para deletar livros do Redis
async def deletar_livros_redis():
    await asyncio.to_thread(r.delete, "livros")

# Endpoints

@app.get("/livros")
async def listar_livros():
    cached = r.get("livros")
    if cached:
        return json.loads(cached)
    await salvar_livros_redis()
    return livros_db

@app.post("/livros")
async def adicionar_livro(livro: Livro):
    # Evitar duplicidade de ID
    if any(l.id == livro.id for l in livros_db):
        raise HTTPException(status_code=400, detail="Livro com este ID já existe")
    livros_db.append(livro)
    await salvar_livros_redis()
    return {"mensagem": "Livro adicionado com sucesso!"}

@app.put("/livros/{livro_id}")
async def atualizar_livro(livro_id: int, livro: Livro):
    # Buscar o livro pelo ID
    for idx, l in enumerate(livros_db):
        if l.id == livro_id:
            livros_db[idx] = livro
            await salvar_livros_redis()
            return {"mensagem": "Livro atualizado com sucesso!"}
    raise HTTPException(status_code=404, detail="Livro não encontrado")

@app.delete("/livros/{livro_id}")
async def remover_livro(livro_id: int):
    global livros_db
    livros_db = [l for l in livros_db if l.id != livro_id]
    await deletar_livros_redis()
    return {"mensagem": "Livro removido e cache atualizado!"}

livros_db.extend([
    Livro(id="1", titulo="Python Essencial", autor="alguem"),
    Livro(id="2", titulo="Aulas", autor="ebac"),
])