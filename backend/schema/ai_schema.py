from pydantic import BaseModel
from typing import List


class RagSchema(BaseModel):
    text:str
    embedding: List[float]
    source:str

class RagAnsSchema(BaseModel):
    query:str