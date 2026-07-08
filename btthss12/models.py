# Chứa tất cả các bảng trong DATABASE
import database
from sqlalchemy import Column, Integer, String


class DocumentModel(database.Base):
    # Tên bảng trong database
    __tablename__ = "documents"

    # Các thuộc tính, cột của bảng

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(100), nullable=False)
    subject = Column(String(50), nullable=False)
    document_type = Column(String(30), nullable=False)
    file_url = Column(String(255), nullable=False)
