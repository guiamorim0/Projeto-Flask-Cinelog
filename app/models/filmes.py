from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from bson import ObjectId

class Filme(BaseModel):
    id: Optional[ObjectId] = Field(None, alias='_id')
    titulo: str
    genero: str
    ano: int
    duracao_min: int
    sinopse: Optional[str] = None

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True
    )

class FilmeDBModel(Filme):
    def model_dump(self, *args, **kwargs):
        data = super().model_dump(*args, **kwargs)
        if self.id:
            data['_id'] = str(data['_id'])
        return data

class UpdateFilme(BaseModel):
    titulo: Optional[str] = None
    genero: Optional[str] = None
    ano: Optional[int] = None
    duracao_min: Optional[int] = None
    sinopse: Optional[str] = None