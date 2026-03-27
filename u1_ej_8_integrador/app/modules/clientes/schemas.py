from pydantic import BaseModel, Field, EmailStr
from typing import Optional


class ClienteBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100, example="Juan Pérez")
    email: str = Field(..., example="juan.perez@email.com")
    telefono: str = Field(..., pattern=r"^\+?\d{7,15}$", example="+5491123456789")
    ciudad: str = Field(..., min_length=2, example="Buenos Aires")
    activo: bool = True
    saldo_deuda: float = Field(default=0.0, ge=0, example=1500.0)


class ClienteCreate(ClienteBase):
    pass  # Exige todos los campos obligatorios de Base


class ClienteUpdate(BaseModel):
    # Para PATCH futuro — todos los campos opcionales
    nombre: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[str] = None
    telefono: Optional[str] = Field(None, pattern=r"^\+?\d{7,15}$")
    ciudad: Optional[str] = Field(None, min_length=2)
    activo: Optional[bool] = None
    saldo_deuda: Optional[float] = Field(None, ge=0)


class ClienteRead(ClienteBase):
    id: int  # Contrato de salida: siempre incluye el ID generado


class ClienteEstadoCuentaResponse(BaseModel):
    id: int
    nombre: str
    saldo_deuda: float
    tiene_deuda: bool
    activo: bool
    mensaje: str