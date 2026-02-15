#modelos Pydantic (request/response)
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class LoginRequest(BaseModel):
    correo: EmailStr
    password: str = Field(min_length=1, max_length=72)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserCreate(BaseModel):
    nombre: str
    correo: EmailStr
    telefono: str
    password: str = Field(min_length=6, max_length=72)

class UserResponse(BaseModel):
    idUsuario: int
    Nombre: str
    Correo: str
    Telefono: str



class DocumentoResponse(BaseModel):
    idDocumento: int
    Nombre: str
    mime_type: str
    tipo: str
    tamano: int
    CreadoEn: datetime

    class Config:
        from_attributes = True

