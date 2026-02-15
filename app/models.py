#tablas SQLAlchemy (Usuario, etc.)
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, BigInteger
from app.database import Base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

class Usuario(Base):
    __tablename__ = "Usuario"

    idUsuario = Column(Integer, primary_key=True, index=True)
    Nombre = Column(String(100), nullable=False)
    Correo = Column(String(150), nullable=False, unique=True, index=True)
    Telefono = Column(String(25), nullable=False)
    Contrasena_hash = Column(String(255), nullable=False)
    CreadoEn = Column(DateTime, server_default=func.now())
    ModificadoEn = Column(DateTime, server_default=func.now(), onupdate=func.now())


    documentos = relationship("Documento", back_populates="usuario")



class Documento(Base):
    __tablename__ = "Documento"

    idDocumento = Column(Integer, primary_key=True, index=True)

    Nombre = Column(String(255), nullable=False)  # nombre original
    mime_type = Column(String(100), nullable=False)
    tipo = Column(String(50), nullable=False)  # INE, contrato, etc.
    ruta = Column(String(255), nullable=False)
    tamano = Column(BigInteger, nullable=False)

    CreadoEn = Column(DateTime, server_default=func.now())

    usuario_id = Column(Integer, ForeignKey("Usuario.idUsuario"), nullable=False, index=True)

    usuario = relationship("Usuario", back_populates="documentos")