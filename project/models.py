from sqlalchemy import Column, Integer, String, ForeignKey, DECIMAL, Date
from sqlalchemy.orm import relationship
from database import Base

class Cliente(Base):
    _tablename_ = "cliente"

    id_cliente = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    telefono = Column(String(30))
    direccion = Column(String(100))
    correo = Column(String(100))
    contraseña_c = Column(String(40), nullable=False)

    pedidos = relationship("Pedido", back_populates="cliente")
    facturas = relationship("Factura", back_populates="cliente")


class Pedido(Base):
    _tablename_ = "pedido"

    id_pedido = Column(Integer, primary_key=True, index=True)
    id_cliente = Column(Integer, ForeignKey("cliente.id_cliente"))
    fecha_pedido = Column(Date)
    estado = Column(String(20))
    tipo_mt = Column(String(30))

    cliente = relationship("Cliente", back_populates="pedidos")


class Factura(Base):
    _tablename_ = "factura"

    id_factura = Column(Integer, primary_key=True, index=True)
    id_cliente = Column(Integer, ForeignKey("cliente.id_cliente"))
    fecha = Column(Date)
    precio_por_kg = Column(DECIMAL(10, 2))
    total = Column(DECIMAL(10, 2))

    cliente = relationship("Cliente", back_populates="facturas")