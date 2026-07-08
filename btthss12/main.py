from fastapi import FastAPI, Depends, HTTPException, status
from database import Base, engine
from models import *
from sqlalchemy.orm import Session
from database import *
from schemas import *
from documentservice import *

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Chạy dự án thành công"}


# Code API để lấy danh sách tài liệu học tập
@app.get("/documents", response_model=GetDocumentsResponse, status_code=status.HTTP_200_OK)
def handle_get_documents(db: Session = Depends(get_database)):
    documents_db = get_documents_service(db)
    return {
        'message': 'Lay danh sach thanh cong',
        'data': documents_db
    }


# Code API để thêm tài liệu học tập mới vào database
@app.post("/documents", response_model=CreateDocumentResponse, status_code=status.HTTP_201_CREATED)
def handle_create_document(new_document: CreateDocumentRequest, db: Session = Depends(get_database)):
    new_document_db = create_document_service(new_document, db)
    if not new_document_db:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail='Server Error')
    return {
        'message': 'Them thanh cong',
        'data': new_document_db
    }


# Code API để xoá tài liệu học tập theo id
@app.delete("/documents/{document_id}", response_model=DeleteDocumentResponse, status_code=status.HTTP_200_OK)
def handle_delete_document(document_id: int, db: Session = Depends(get_database)):
    is_delete_document = delete_document_service(document_id=document_id, db=db)
    if not is_delete_document:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Khong tim thay ID")
    return {
        'message': 'Xoa thanh cong',
        'data': is_delete_document
    }
