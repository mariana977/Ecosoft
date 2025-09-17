from pydantic import BaseModel
from typing import Optional, List
from datetime import date

# CLIENTE
class ClienteBase(BaseModel):
    nombre: str
    apellido: str
    telefono: Optional[str]
    direccion: Optional[str]
    correo: Optional[str]
    contraseña_c: str

class ClienteCreate(ClienteBase):
    pass

class ClienteResponse(ClienteBase):
    id_cliente: int
    class Config:
        orm_mode = True

# PEDIDO
class PedidoBase(BaseModel):
    fecha_pedido: Optional[date]
    estado: Optional[str]
    tipo_mt: Optional[str]

class PedidoCreate(PedidoBase):
    id_cliente: int

class PedidoResponse(PedidoBase):
    id_pedido: int
    cliente: Optional[ClienteResponse]
    class Config:
        orm_mode = True