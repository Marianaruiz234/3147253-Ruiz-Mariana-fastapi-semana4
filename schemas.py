from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UsuarioBase(BaseModel):
    nombre: str
    email: str

class UsuarioCreate(UsuarioBase): pass

class Usuario(UsuarioBase):
    id: int
    class Config:
        orm_mode = True


class LibroBase(BaseModel):
    titulo: str
    autor: str
    ejemplares: int

class LibroCreate(LibroBase): pass

class Libro(LibroBase):
    id: int
    class Config:
        orm_mode = True


class PrestamoBase(BaseModel):
    usuario_id: int
    libro_id: int

class PrestamoCreate(PrestamoBase):
    fecha_prestamo: datetime

class Prestamo(PrestamoBase):
    id: int
    fecha_prestamo: datetime
    fecha_devolucion: Optional[datetime]
    class Config:
        orm_mode = True
