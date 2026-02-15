#Para levantar fastAPI y registrar rutas
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Usuario
from app.schemas import LoginRequest, TokenResponse
from app.auth import verify_password
from app.jwt_utils import create_access_token

from app.schemas import UserCreate, UserResponse
from app.auth import hash_password

from app.deps import get_current_user_id
from app.documents import router as documents_router



import app.models as models




app = FastAPI()
app.include_router(documents_router)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/auth/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(models.Usuario).filter(models.Usuario.Correo == payload.correo).first()
    if not user:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    if not verify_password(payload.password, user.Contrasena_hash):
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    token = create_access_token(user_id=user.idUsuario)
    return {"access_token": token, "token_type": "bearer"}

@app.post("/users", response_model=UserResponse)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):

    existing = db.query(Usuario).filter(Usuario.Correo == payload.correo).first()
    if existing:
        raise HTTPException(status_code=400, detail="Correo ya registrado")

    new_user = Usuario(
        Nombre=payload.nombre,
        Correo=payload.correo,
        Telefono=payload.telefono,
        Contrasena_hash=hash_password(payload.password),
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

# Endpoint de prueba para confirmar que el token sirve
@app.get("/me")
def me(user_id: int = Depends(get_current_user_id)):
    return {"user_id": user_id}