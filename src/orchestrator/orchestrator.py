import json
import logging
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional


class Orchestrator:
    """
    Classe responsável por monitorar a entrada e a execução
    do fluxo de análise de processos judiciais.
    Substitui o uso de n8n como ferramenta de orquestração.
    """

    def __init__(self, log_dir: str = "src/orchestrator/logs"):
        Path(log_dir).mkdir(parents=True, exist_ok=True)
        log_file = Path(log_dir) / "process_analyze.log"
        logging.basicConfig(
            filename=log_file,
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
        )
        self.log_file = log_file

    def log_input(self, client_host: str, numero_processo: str):
        """Registra o recebimento de uma requisição.

        Args:
            client_host (str): host do solicitador.
            numero_processo (str): número do processo que vai ser analisado.
        """
        log_data = {
            "timestamp": datetime.now().isoformat(),
            "event": "input_received",
            "client_host": client_host,
            "processo_numero": numero_processo,
        }
        logging.info(json.dumps(log_data, ensure_ascii=False))

    def log_output(self, numero_processo: str, result: Dict[str, Any], latency: float):
        """Registra o resultado da análise e o tempo de execução.

        Args:
            numero_processo (str): número do processo que vai ser analisado.
            result (Dict[str, Any]): Resultado da análise.
            latency (float): latência.
        """
        if hasattr(result, "dict"):
            result = result.dict()
        log_data = {
            "timestamp": datetime.now().isoformat(),
            "event": "analysis_completed",
            "processo_numero": numero_processo,
            "decision": result.get("decision"),
            "citacoes": result.get("citacoes", []),
            "latency_s": round(latency, 3),
        }
        logging.info(json.dumps(log_data, ensure_ascii=False))

    def log_error(self, numero_processo: Optional[str], error: str, latency: float):
        """Registra falhas no processo de análise.

        Args:
            numero_processo (Optional[str]): número do processo que vai ser analisado.
            error (str): Erro gerado.
            latency (float): Latência.
        """
        log_data = {
            "timestamp": datetime.now().isoformat(),
            "event": "error",
            "processo_numero": numero_processo,
            "error": error,
            "latency_s": round(latency, 3),
        }
        logging.error(json.dumps(log_data, ensure_ascii=False))
