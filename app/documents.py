# app/documents.py
# Router completo para:
#  - POST /documents/upload  (multipart: tipo + archivo) con validaciones MIME y tamaño 5MB
#  - GET  /documents
#  - GET  /documents/{id}/download (para validar ownership y descargar)

# app/documents.py

from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException, status
from fastapi.responses import FileResponse
from pathlib import Path
import uuid
import os

from app.deps import get_current_user_id
from app.database import get_db
from app.models import Documento
from app.schemas import DocumentoResponse

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

MAX_SIZE_BYTES = 5 * 1024 * 1024  # 5MB
ALLOWED_MIME = {"application/pdf", "image/jpeg", "image/png"}
ALLOWED_EXT = {".pdf", ".jpg", ".jpeg", ".png"}


@router.post("/upload", response_model=DocumentoResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(
    tipo: str = Form(...),
    archivo: UploadFile = File(...),
    user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
):
    tipo = tipo.strip()
    if not tipo:
        raise HTTPException(status_code=400, detail="El campo 'tipo' es obligatorio")

    if archivo.content_type not in ALLOWED_MIME:
        raise HTTPException(
            status_code=400,
            detail="Tipo de archivo no permitido. Solo PDF, JPG o PNG.",
        )

    ext = Path(archivo.filename).suffix.lower()
    if ext not in ALLOWED_EXT:
        raise HTTPException(
            status_code=400,
            detail="Extensión no permitida. Solo .pdf, .jpg, .jpeg, .png.",
        )

    content = await archivo.read()
    size = len(content)

    if size == 0:
        raise HTTPException(status_code=400, detail="Archivo vacío")
    if size > MAX_SIZE_BYTES:
        raise HTTPException(status_code=400, detail="Archivo excede 5 MB")

    stored_filename = f"{uuid.uuid4().hex}{ext}"
    storage_path = UPLOAD_DIR / stored_filename

    try:
        with open(storage_path, "wb") as f:
            f.write(content)
    except Exception:
        raise HTTPException(status_code=500, detail="No se pudo guardar el archivo")

    doc = Documento(
        usuario_id=user_id,
        tipo=tipo,
        Nombre=archivo.filename,
        mime_type=archivo.content_type,
        ruta=str(storage_path),
        tamano=size,
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)

    return doc


@router.get("", response_model=list[DocumentoResponse])
def list_documents(
    user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
):
    return (
        db.query(Documento)
        .filter(Documento.usuario_id == user_id)
        .order_by(Documento.CreadoEn.desc())
        .all()
    )


@router.get("/{idDocumento}/download")
def download_document(
    idDocumento: int,
    user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
):
    doc = (
        db.query(Documento)
        .filter(
            Documento.idDocumento == idDocumento,
            Documento.usuario_id == user_id,
        )
        .first()
    )

    if not doc:
        raise HTTPException(status_code=404, detail="Documento no encontrado")

    if not os.path.exists(doc.ruta):
        raise HTTPException(status_code=404, detail="Archivo no disponible en servidor")

    return FileResponse(
        path=doc.ruta,
        media_type=doc.mime_type,
        filename=doc.Nombre,
    )
