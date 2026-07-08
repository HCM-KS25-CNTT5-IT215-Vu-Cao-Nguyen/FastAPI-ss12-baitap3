from sqlalchemy.orm import Mapped, mapped_column
from database import Base
from sqlalchemy import String


class DocumentModel(Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255))
    subject: Mapped[str] = mapped_column(String(255))
    document_type: Mapped[str] = mapped_column(String(255))
    file_url: Mapped[str] = mapped_column(String(255))