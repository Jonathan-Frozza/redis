# API de Livros com Redis

Esta é uma API simples de gerenciamento de livros utilizando **FastAPI** e **Redis** como cache para otimizar o desempenho das consultas.

---

## **Pré-requisitos**

- docker, docker-compose/podman-compose

---

## **Rodando a aplicação**

1. Clone este repositório ou copie os arquivos para uma pasta local.
2. Certifique-se de ter os arquivos:
   - `Dockerfile`
   - `docker-compose.yml`
   - `requirements.txt`
   - `main.py`
3. No terminal, dentro da pasta do projeto, rode:

```bash
docker-compose up --build
```

comandos para os Endpoints
```bash
Get: curl -X GET http://localhost:8000/livros

Post: curl -X POST http://localhost:8000/livros \
-H "Content-Type: application/json" \
-d '{"id":1,"titulo":"O Senhor dos Anéis","autor":"J.R.R. Tolkien"}'

Delete: curl -X DELETE http://localhost:8000/livros/Id

Put: curl -X PUT http://localhost:8000/livros/id \
-H "Content-Type: application/json" \
-d '{"id":1,"titulo":"O Hobbit","autor":"J.R.R. Tolkien"}'