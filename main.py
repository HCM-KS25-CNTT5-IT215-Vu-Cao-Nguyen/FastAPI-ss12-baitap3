from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database import Base, SessionLocal, engine
from schemas import DocumentCreate
from service import (
    create_document_service,
    delete_document_service,
    get_documents_service,
)

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/documents")
def get_documents(db: Session = Depends(get_db)):
    return get_documents_service(db)


@app.post("/documents")
def create_document(
    document: DocumentCreate,
    db: Session = Depends(get_db)
):
    return create_document_service(db, document)


@app.delete("/documents/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    document = delete_document_service(db, document_id)

    return {
        "message": "Xóa tài liệu thành công",
        "data": document
    }