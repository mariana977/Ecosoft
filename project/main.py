from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, schemas, crud
from database import SessionLocal, engine, Base

# Crear tablas si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(title="DyM_RECICLAJE API")

# Dependencia de sesión
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# RUTAS CLIENTE
@app.post("/clientes/", response_model=schemas.ClienteResponse)
def crear_cliente(cliente: schemas.ClienteCreate, db: Session = Depends(get_db)):
    return crud.create_cliente(db, cliente)

@app.get("/clientes/", response_model=list[schemas.ClienteResponse])
def listar_clientes(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_clientes(db, skip, limit)

# RUTAS PEDIDO
@app.post("/pedidos/", response_model=schemas.PedidoResponse)
def crear_pedido(pedido: schemas.PedidoCreate, db: Session = Depends(get_db)):
    return crud.create_pedido(db, pedido)

@app.get("/pedidos/", response_model=list[schemas.PedidoResponse])
def listar_pedidos(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_pedidos(db, skip, limit)