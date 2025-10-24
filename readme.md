# Verificador de Processos Judiciais - JusCash Case

Esta é a solução para o "Case Analista de ML/IA - Verificador de Processos Judiciais" da JusCash. O objetivo é automatizar a análise de processos judiciais, utilizando um LLM (Gemini) para consolidar a decisão (`approved`, `rejected`, `incomplete`) com base em uma Política de Negócio.

A solução é composta por uma API em FastAPI, uma interface visual em Streamlit e um módulo de orquestração em Python para monitoramento e logging.

## 🌐 Link Público da Aplicação

A aplicação (API + UI) está hospedada e acessível publicamente nos seguintes links:

  * **Interface Visual (Streamlit):** `https://case-juscash-production.up.railway.app`
  * **API (Swagger Docs):** `https://case-juscash-production.up.railway.app/docs`
  * **API (Health Check):** `https://case-juscash-production.up.railway.app/health`

## 🌐 Link Local da Aplicação

A aplicação (API + UI) está hospedada e acessível publicamente nos seguintes links:

  * **Interface Visual (Streamlit):** `http://localhost:8501`
  * **API (Swagger Docs):** `http://localhost:8000/docs`
  * **API (Health Check):** `http://localhost:8000/health`


## 🛠️ Tecnologias Utilizadas

  * **Backend:** Python, FastAPI
  * **Frontend (UI):** Streamlit
  * **LLM & Orquestração:** Google Gemini, LangChain
  * **Deploy:** Docker, Railway (ou Render/etc.)
  * **Validação:** Pydantic
  * **Monitoramento:** Módulo de Orquestração customizado (Logging)

## ⚙️ Configuração (Variáveis de Ambiente)

Antes de executar o projeto localmente, é necessário configurar as variáveis de ambiente.

1.  Renomeie o arquivo `.env.example` para `.env`.
2.  Preencha o valor da sua `GOOGLE_API_KEY`:
3.  Preencha o valor `API_BASE_URL` com o link http://localhost:8000

<!-- end list -->

```ini
# .env
GOOGLE_API_KEY="SUA_API_KEY_AQUI"
```

## 🚀 Executando Localmente com Docker

Para executar a API em um ambiente isolado usando **Docker**, siga os passos abaixo:

```bash
# 1️⃣ Construir a imagem
docker-compose build

# 2️⃣ Iniciar o container
docker-compose up
```

A API estará disponível em: `http://localhost:8000`

Para executar em segundo plano:

```bash
docker-compose up -d
```

Para verificar os logs:

```bash
docker logs juscash-api
```

-----

## 🔗 Endpoints da API

A documentação completa da API (OpenAPI/Swagger) está disponível automaticamente após a execução.

  * **Documentação (Swagger UI):** `http://localhost:8000/docs`

### Health Check

Endpoint obrigatório para verificação de status.

  * **Endpoint:** `GET /health`
  * **Resposta (Sucesso):**
    ```json
    {
      "status": "ok",
      "timestamp": "2025-10-24T17:30:00.000Z"
    }
    ```

### Análise de Processo

Endpoint principal que recebe os dados do processo e retorna a análise do LLM.

  * **Endpoint:** `POST /processes/analyze`
  * **Body (Exemplo de Input):** (Deve seguir o `Processo` schema)
    ```json
    {
      "numeroProcesso": "0001234-56.2023.4.05.8100",
      "classe": "Cumprimento de Sentença contra a Fazenda Pública",
      "orgaoJulgador": "19 VARA FEDERAL SOBRAL/CE",
      "ultimaDistribuicao": "2024-11-18T23:15:44.1302",
      "assunto": "Rural (Art. 48/51)",
      "segredoJustica": false,
      "justicaGratuita": true,
      "siglaTribunal": "TRF5",
      "esfera": "Federal",
      "documentos": [
        {
          "id": "DOC-1-1",
          "dataHoraJuntada": "2023-09-10T10:12:05.000",
          "nome": "Sentença de Mérito",
          "texto": "..."
        },
        {
          "id": "DOC-1-2",
          "dataHoraJuntada": "2023-12-12T09:05:30.000",
          "nome": "Certidão de Trânsito em Julgado",
          "texto": "..."
        }
      ],
      "movimentos": [
        {
          "dataHora": "2024-01-20T11:22:33.000",
          "descricao": "Iniciado cumprimento definitivo de sentença."
        }
      ]
    }
    ```
  * **Resposta (Exemplo de Output):** (JSON Estruturado obrigatório)
    ```json
    {
      "decision": "approved",
      "rationale": "Trânsito em julgado comprovado e fase de execução iniciada. Valor da condenação informado e superior ao limite mínimo. Não se enquadra em nenhuma regra de rejeição.",
      "citacoes": [
        "POL-1",
        "POL-2"
      ]
    }
    ```