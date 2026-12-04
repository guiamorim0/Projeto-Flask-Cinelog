from pydantic import BaseModel
from typing import Optional
from datetime import date

class Avaliacao(BaseModel):
    filme_id: str
    nota: int
    data: date
    comentario: Optional[str] = None