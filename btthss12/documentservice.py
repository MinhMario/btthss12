from schemas import CreateDocumentRequest
from sqlalchemy.orm import Session
from models import *


def get_documents_service(db: Session):
    documents_db = db.query(DocumentModel).all()
    return documents_db


def create_document_service(new_document: CreateDocumentRequest, db: Session):
    new_document_db = DocumentModel(
        title=new_document.title,
        subject=new_document.subject,
        document_type=new_document.document_type,
        file_url=new_document.file_url
    )
    db.add(new_document_db)
    db.commit()
    db.refresh(new_document_db)

    return new_document_db


def delete_document_service(document_id: int, db: Session):
    find_document_db = db.query(DocumentModel).filter(DocumentModel.id == document_id).first()

    if find_document_db:
        db.delete(find_document_db)
        db.commit()
        return True
    return False
