import pytest
from unittest.mock import patch
from pathlib import Path
from src.services.analyze_processes_service import AnalyzeProcessesService
from src.schemas.processes_model import Processo, LLMProcessOutput

@pytest.fixture
def fake_processo() -> Processo:
    return Processo(
        numeroProcesso="0001234-56.2023.4.05.8100",
        classe="Cumprimento de Sentença contra a Fazenda Pública",
        orgaoJulgador="19ª VARA FEDERAL - SOBRAL/CE",
        ultimaDistribuicao="2024-11-18T23:15:44.130Z",
        assunto="Rural (Art. 48/51)",
        segredoJustica=False,
        justicaGratuita=True,
        siglaTribunal="TRF5",
        esfera="Federal",
        documentos=[],
        movimentos=[]
    )

@pytest.fixture
def service() -> AnalyzeProcessesService:
    return AnalyzeProcessesService(version_prompt="v1")


def test_service_init(service: AnalyzeProcessesService):
    """Verifica se a classe carrega o prompt corretamente."""
    assert hasattr(service, "_AnalyzeProcessesService__prompt_template")
    assert "<processo_data>" in service._AnalyzeProcessesService__prompt_template

def test_prompt_replacement(service: AnalyzeProcessesService, fake_processo: Processo):
    """Verifica se o JSON do processo é inserido no prompt."""
    data_processes = fake_processo.model_dump_json(indent=2)
    prompt_with_data = service._AnalyzeProcessesService__prompt_template.replace("<processo_data>", data_processes)
    assert data_processes in prompt_with_data
