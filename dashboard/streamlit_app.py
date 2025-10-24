import logging
import os
from datetime import date, datetime

import pandas as pd
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("API_BASE_URL")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

API_URL = BASE_URL + "/processes/analyze"

PRESET_DATA = {
    "numeroProcesso": "0001234-56.2023.4.05.8100",
    "classe": "Cumprimento de Sentença contra a Fazenda Pública",
    "orgaoJulgador": "19ª VARA FEDERAL - SOBRAL/CE",
    "ultimaDistribuicao": "2024-11-18T23:15:44.130Z",
    "assunto": "Rural (Art. 48/51)",
    "segredoJustica": False,
    "justicaGratuita": True,
    "siglaTribunal": "TRF5",
    "esfera": "Federal",
    "documentos": [
        {
            "id": "DOC-1-1",
            "dataHoraJuntada": "2023-09-10T10:12:05.000",
            "nome": "Sentença de Mérito",
            "texto": "PODER JUDICIÁRIO\n19ª VARA FEDERAL – SOBRAL/CE\n\nProcesso...",
        },
        {
            "id": "DOC-1-2",
            "dataHoraJuntada": "2023-12-12T09:05:30.000",
            "nome": "Certidão de Trânsito em Julgado",
            "texto": "CERTIDÃO DE TRÂNSITO EM JULGADO\n\nCertifico, para os devidos fins...",
        },
        {
            "id": "DOC-1-3",
            "dataHoraJuntada": "2024-02-15T14:00:10.000",
            "nome": "Planilha de Cálculos",
            "texto": "PLANILHA DE CÁLCULOS\n\nA parte exequente apresentou...",
        },
        {
            "id": "DOC-1-4",
            "dataHoraJuntada": "2024-04-01T16:41:20.000",
            "nome": "Requisição (RPV)",
            "texto": "REQUISIÇÃO DE PEQUENO VALOR – RPV\n\nExpede-se o presente...",
        },
    ],
    "movimentos": [
        {
            "dataHora": "2024-01-20T11:22:33.000",
            "descricao": "Iniciado cumprimento definitivo de sentença.",
        },
        {
            "dataHora": "2024-03-05T09:15:00.000",
            "descricao": "Intimação do ente público para pagamento.",
        },
        {
            "dataHora": "2024-05-02T18:22:26.000",
            "descricao": "Decorrido prazo de impugnação sem manifestação.",
        },
    ],
}


def parse_iso_date(date_string: str) -> date:
    """Converte string ISO (com ou sem 'Z') para objeto date."""
    if date_string.endswith("Z"):
        date_string = date_string.replace("Z", "+00:00")
    return datetime.fromisoformat(date_string).date()


def initialize_state():
    """Preenche o st.session_state com os dados de PRESET na primeira execução."""
    if "data_initialized" in st.session_state:
        return

    st.session_state.numeroProcesso = PRESET_DATA["numeroProcesso"]
    st.session_state.classe = PRESET_DATA["classe"]
    st.session_state.orgaoJulgador = PRESET_DATA["orgaoJulgador"]
    st.session_state.ultimaDistribuicao = parse_iso_date(
        PRESET_DATA["ultimaDistribuicao"]
    )
    st.session_state.assunto = PRESET_DATA["assunto"]
    st.session_state.segredoJustica = PRESET_DATA["segredoJustica"]
    st.session_state.justicaGratuita = PRESET_DATA["justicaGratuita"]
    st.session_state.siglaTribunal = PRESET_DATA["siglaTribunal"]
    st.session_state.esfera = PRESET_DATA["esfera"]
    num_docs = len(PRESET_DATA["documentos"])
    st.session_state.num_docs = num_docs
    for i in range(num_docs):
        doc = PRESET_DATA["documentos"][i]
        st.session_state[f"doc_nome_{i}"] = doc["nome"]
        st.session_state[f"doc_data_{i}"] = parse_iso_date(doc["dataHoraJuntada"])
        st.session_state[f"doc_texto_{i}"] = doc["texto"]
    num_movs = len(PRESET_DATA["movimentos"])
    st.session_state.num_movs = num_movs
    for i in range(num_movs):
        mov = PRESET_DATA["movimentos"][i]
        st.session_state[f"mov_desc_{i}"] = mov["descricao"]
        st.session_state[f"mov_data_{i}"] = parse_iso_date(mov["dataHora"])

    st.session_state.data_initialized = True


def render_process_info_form():
    """Renderiza os campos de formulário para as informações básicas do processo."""
    st.subheader("📄 Informações do Processo")

    esfera_options = ["Federal", "Estadual", "Trabalhista", "Eleitoral"]

    col1, col2 = st.columns(2)
    with col1:
        st.text_input("Número do Processo", key="numeroProcesso")
        st.text_input("Classe", key="classe")
        st.text_input("Órgão Julgador", key="orgaoJulgador")
        st.date_input("Data da Última Distribuição", key="ultimaDistribuicao")

    with col2:
        st.text_input("Assunto", key="assunto")
        st.text_input("Sigla do Tribunal", key="siglaTribunal")
        # O widget 'key' agora corresponde ao valor em st.session_state ("Federal")
        st.selectbox("Esfera", esfera_options, key="esfera")

        sub_col1, sub_col2 = st.columns(2)
        with sub_col1:
            st.checkbox("Segredo de Justiça", key="segredoJustica")
        with sub_col2:
            st.checkbox("Justiça Gratuita", key="justicaGratuita")


def render_documents_form():
    """Renderiza os campos de formulário para os documentos do processo."""
    st.subheader("📑 Documentos do Processo")
    num_docs = st.number_input(
        "Quantidade de documentos", min_value=1, max_value=20, step=1, key="num_docs"
    )

    for i in range(num_docs):
        with st.expander(f"Documento {i + 1}", expanded=(i == 0)):
            st.text_input(f"Nome do documento {i + 1}", key=f"doc_nome_{i}")
            st.date_input(f"Data de Juntada {i + 1}", key=f"doc_data_{i}")
            st.text_area(
                f"Texto do documento {i + 1}", key=f"doc_texto_{i}", height=150
            )


def render_movements_form():
    """Renderiza os campos de formulário para os movimentos processuais."""
    st.subheader("🔄 Movimentos Processuais")
    num_movs = st.number_input(
        "Quantidade de movimentos", min_value=1, max_value=20, step=1, key="num_movs"
    )

    for i in range(num_movs):
        st.markdown(f"**Movimento {i + 1}**")
        col1, col2 = st.columns([3, 1])
        with col1:
            st.text_input(
                f"Descrição {i + 1}", key=f"mov_desc_{i}", label_visibility="collapsed"
            )
        with col2:
            st.date_input(
                f"Data {i + 1}", key=f"mov_data_{i}", label_visibility="collapsed"
            )


def build_payload_from_state() -> dict:
    """Monta o payload final lendo diretamente do st.session_state."""

    payload = {
        "numeroProcesso": st.session_state.numeroProcesso,
        "classe": st.session_state.classe,
        "orgaoJulgador": st.session_state.orgaoJulgador,
        "ultimaDistribuicao": st.session_state.ultimaDistribuicao.isoformat(),
        "assunto": st.session_state.assunto,
        "segredoJustica": st.session_state.segredoJustica,
        "justicaGratuita": st.session_state.justicaGratuita,
        "siglaTribunal": st.session_state.siglaTribunal,
        "esfera": st.session_state.esfera,
        "documentos": [],
        "movimentos": [],
    }

    for i in range(st.session_state.num_docs):
        if f"doc_nome_{i}" in st.session_state:
            payload["documentos"].append(
                {
                    "id": f"DOC-{i + 1}",
                    "dataHoraJuntada": st.session_state[f"doc_data_{i}"].isoformat(),
                    "nome": st.session_state[f"doc_nome_{i}"],
                    "texto": st.session_state[f"doc_texto_{i}"],
                }
            )
    for i in range(st.session_state.num_movs):
        if f"mov_desc_{i}" in st.session_state:
            payload["movimentos"].append(
                {
                    "dataHora": st.session_state[f"mov_data_{i}"].isoformat(),
                    "descricao": st.session_state[f"mov_desc_{i}"],
                }
            )

    return payload


def render_analysis_results(result: dict):
    """Exibe os resultados da análise da API de forma visual."""
    decision = result.get("decision", "N/A")
    rationale = result.get("rationale", "Nenhuma fundamentação fornecida.")
    citations = result.get("citations", [])

    st.subheader("Resultado da Análise")
    st.metric(label="Decisão", value=decision)
    st.divider()

    st.subheader("Fundamentação (Rationale)")
    st.markdown(f"> {rationale}")

    st.subheader("Citações e Fontes")
    if citations:
        for i, citation in enumerate(citations, 1):
            st.markdown(f"**{i}.** {citation}")
    else:
        st.info("Nenhuma citação encontrada.")

    with st.expander("Ver dados brutos (JSON)", expanded=False):
        st.json(result)


def handle_analysis_request(payload: dict):
    """Envia o payload para a API e exibe a resposta."""
    st.info("Enviando dados para a API de análise...")
    response = None
    with st.spinner("Aguarde..."):
        try:
            response = requests.post(API_URL, json=payload, timeout=30)
            response.raise_for_status()  # Lança um erro para status 4xx ou 5xx
            result = response.json()
            st.success("✅ Análise concluída com sucesso!")
            render_analysis_results(result)
            logger.info(
                f"Análise bem-sucedida para o processo {payload.get('numeroProcesso')}"
            )

        except requests.exceptions.HTTPError as http_err:
            if response is not None:
                st.error(f"Erro HTTP {response.status_code}: {response.text}")
                logger.error(f"HTTPError: {http_err} - {response.text}")
            else:
                st.error(f"Erro HTTP: {http_err}")
                logger.error(f"HTTPError: {http_err} (sem objeto response)")
        except requests.exceptions.ConnectionError as conn_err:
            st.error(f"Erro de Conexão: Não foi possível conectar à API em {API_URL}.")
            logger.error(f"ConnectionError: {conn_err}")
        except requests.exceptions.Timeout as timeout_err:
            st.error("Erro: A requisição demorou muito (timeout).")
            logger.error(f"Timeout: {timeout_err}")
        except Exception as e:
            st.error(f"Ocorreu um erro inesperado: {e}")
            logger.exception("Erro inesperado na chamada da API")


def main():
    """Função principal para rodar a aplicação Streamlit."""
    st.set_page_config(
        page_title="JusCash - Process Analyzer", page_icon="⚖️", layout="wide"
    )

    initialize_state()

    st.title("⚖️ JusCash - Process Analyzer Dashboard")
    st.caption("Envie os dados de um processo para análise via API FastAPI")
    st.divider()

    tab1, tab2, tab3 = st.tabs(
        ["📄 Informações Básicas", "📑 Documentos", "🔄 Movimentos"]
    )

    with tab1:
        render_process_info_form()
    with tab2:
        render_documents_form()
    with tab3:
        render_movements_form()

    st.divider()

    if st.button("🔍 Analisar Processo", type="primary", use_container_width=True):
        full_payload = build_payload_from_state()
        handle_analysis_request(full_payload)


if __name__ == "__main__":
    main()
