## 🚀 Executando Localmente com Docker

Para executar a API em um ambiente isolado usando **Docker**, siga os passos abaixo:

```bash
# 1️⃣ Construir a imagem
docker-compose build

# 2️⃣ Iniciar o container
docker-compose up
```

A API estará disponível em:

* **Aplicação:** [http://localhost:8000](http://localhost:8000)
* **Endpoint de saúde:** [http://localhost:8000/health](http://localhost:8000/health)
* **Documentação (Swagger UI):** [http://localhost:8000/docs](http://localhost:8000/docs)
* **Rota de análise de processos:** `POST http://localhost:8000/processes/analyze`

Para executar em segundo plano:

```bash
docker-compose up -d
```

Para verificar os logs:

```bash
docker logs juscash-api
```

---
