from fastapi import APIRouter, HTTPException, status
from src.services.analyze_processes_service import AnalyzeProcessesService
from src.schemas.processes_model import Processo, LLMProcessOutput

process_router = APIRouter(
    prefix="/processes",
    tags=["Process analytics"],
)

process_service = AnalyzeProcessesService("v1")

@process_router.post("/analyze", response_model=LLMProcessOutput)
async def analyze_rca(process_data: Processo):
    try:
        analysis_result = process_service.analyze_processes(process_data)
        return analysis_result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Falha na análise. Verifique o log do serviço: {str(e)}",
        )
