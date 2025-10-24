from datetime import datetime
from typing import List

from pydantic import BaseModel, Field


class Documento(BaseModel):
    id: str = Field(description="Identificador único do documento.")
    dataHoraJuntada: datetime = Field(
        description="Data e hora emque o documento foi registrado."
    )
    nome: str = Field(description="Título do documento.")
    texto: str = Field(description="Conteúdo completo do documento.")


class Movimento(BaseModel):
    dataHora: datetime = Field(description="Data e hora em que o movimento ocorreu.")
    descricao: str = Field(
        description="Descrição do evento ou ação processual realizada."
    )


class Processo(BaseModel):
    numeroProcesso: str = Field(description="Número único do processo notribunal.")
    classe: str = Field(description="Tipo ou natureza do processo.")
    orgaoJulgador: str = Field(description="Vara ou órgão que julga o processo.")
    ultimaDistribuicao: datetime = Field(
        description="Data e hora da última distribuição do processo."
    )
    assunto: str = Field(description="Tema ou matéria principal do processo.")
    segredoJustica: bool = Field(
        description="Indica se o processo corre em segredo de justiça (true/false)."
    )
    justicaGratuita: bool = Field(
        description="Indica se há concessão de justiça gratuita (true/false)."
    )
    siglaTribunal: str = Field(description="Sigla do tribunal responsável.")
    esfera: str = Field(description="Esfera da Justiça (Federal ou Estadual).")
    documentos: List[Documento]
    movimentos: List[Movimento]


class LLMProcessOutput(BaseModel):
    decision: str = Field(..., description="Decisão final do processo: 'approved', " \
    "'rejected' ou 'incomplete'.")
    rationale: str = Field(..., description="Justificativa detalhada da decisão baseada " \
    "na política de negócio e nos dados fornecidos.")
    citations: List[str] = Field(..., description="Lista de IDs de políticas (ex: 'POL-1') " \
    "que fundamentam a decisão.")