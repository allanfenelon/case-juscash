import re
from pathlib import Path
from typing import Any, Dict

from src.core.llm_setup import LLM_INSTANCE
from src.schemas.processes_model import LLMProcessOutput, Processo
from src.utils.txt_loader import load_txt


class AnalyzeProcessesService:
    def __init__(self, version_prompt="v1"):
        self.__version_prompt = version_prompt.lower()
        prompts_dir = Path(__file__).parent.parent / "prompts"
        self.__file_name_prompt = (
            prompts_dir / f"process_prompt_{self.__version_prompt}.txt"
        )
        self.__prompt_template = load_txt(self.__file_name_prompt).lower()

    def analyze_processes(self, processo_input: Processo) -> LLMProcessOutput:
        data_processes = processo_input.model_dump_json(indent=2)
        prompt_text = self.__prompt_template.replace("<PROCESSO_DATA>", data_processes)
        try:
            response = LLM_INSTANCE.invoke(prompt_text)
            clean_content = re.sub(
                r"```(?:json)?\n(.*?)```", r"\1", response.content, flags=re.DOTALL
            ).strip()
            parsed_output = LLMProcessOutput.model_validate_json(clean_content)
            return parsed_output
        except Exception as e:
            raise Exception(f"Erro na execução do LLM ou no parsing da saída: {e}")
