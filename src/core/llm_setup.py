from langchain_google_genai import ChatGoogleGenerativeAI

from src.configs.llm_configs import LLM_SETTINGS


def get_gemini_llm():
    """FUnção que retorna a instância da LLM do Google.

    Raises:
        ValueError: GEMINI_API_KEY não encontrada.
        RuntimeError: Falha na conexão/autenticação do Gemini.

    Returns:
        llm <class 'ChatGoogleGenerativeAI'>: Instância da LLM do Google.
    """
    api_key = LLM_SETTINGS.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY não encontrada. Verifique o .env.")
    try:
        model = LLM_SETTINGS.get("MODEL")
        temperature = LLM_SETTINGS.get("TEMPERATURE")
        llm = ChatGoogleGenerativeAI(
            model=model, temperature=temperature, google_api_key=api_key
        )
        return llm
    except Exception as e:
        raise RuntimeError("Falha na conexão/autenticação do Gemini.")


LLM_INSTANCE = get_gemini_llm()
