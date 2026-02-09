from pydantic import BaseModel

class PetsData(BaseModel):
    id: int
    nombre: str
    tipo: str
    color: str
    edad: str
    genero: str
    desc_fisica: str
    desc_personalidad: str
    desc_adicional: str
    esterilizado: int
    vacunas: int
    imagen: str
    equipo: str
    region: str
    comuna: str
    url: str

class PetsDataList(BaseModel):
    data: list[PetsData]

class DefaultResponse(BaseModel):
    message: str