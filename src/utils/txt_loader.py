from pathlib import Path

def load_txt(file_path: str) -> str:
    """Função que retorna um arquivo txt carregado como string.

    Args:
        file_path (str): Path da localização do txt.

    Returns:
        str: txt carregado.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()
