# app/models/news.py
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class NewsArticle(BaseModel):
    """
    Class định nghĩa cấu trúc của một bài báo tài chính.
    Sử dụng Type Hinting nghiêm ngặt để validation dữ liệu.
    """
    id: Optional[int] = None
    ticker: str = Field(..., description="Mã cổ phiếu (VD: FPT, VCB)")
    title: str = Field(..., min_length=10, description="Tiêu đề bài báo")
    content: str = Field(..., description="Nội dung chi tiết để đưa vào Vector DB")
    published_date: datetime = Field(default_factory=datetime.now)

    class Config:
        json_schema_extra = {
            "example": {
                "ticker": "FPT",
                "title": "Doanh thu công nghệ tăng vọt",
                "content": "Theo báo cáo mới nhất, mảng công nghệ mang lại lợi nhuận lớn...",
            }
        }