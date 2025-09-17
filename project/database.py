from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Conexión a MySQL (ajusta user, password y host)
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:tu_password@localhost/DyM_RECICLAJE"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()