from fastapi import APIRouter, HTTPException, status, Request
from src.services.analyze_processes_service import AnalyzeProcessesService
from src.schemas.processes_model import Processo, LLMProcessOutput
from src.orchestrator.orchestrator import Orchestrator
import time

process_router = APIRouter(
    prefix="/processes",
    tags=["Process analytics"],
)

process_service = AnalyzeProcessesService("v1")
orchestrator = Orchestrator()  # instancia global


@process_router.post("/analyze", response_model=LLMProcessOutput)
async def analyze_rca(process_data: Processo, request: Request):
    start = time.time()
    numero_proc = getattr(process_data, "numeroProcesso", "N/A")

    try:
        orchestrator.log_input(request.client.host, numero_proc)
        analysis_result = process_service.analyze_processes(process_data)
        latency = time.time() - start
        orchestrator.log_output(numero_proc, analysis_result, latency)
        return analysis_result
    except Exception as e:
        latency = time.time() - start
        orchestrator.log_error(numero_proc, str(e), latency)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Falha na análise. Verifique o log do orquestrador: {str(e)}",
        )
