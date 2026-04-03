from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.models.news import NewsArticle
from app.services.fetcher import FinanceDataFetcher
from app.services.vector_store import FaissVectorStore
from app.services.generator import RAGGenerator

app = FastAPI(title="Financial RAG API with FAISS")

# Khởi tạo các dịch vụ toàn cục (Global Instances)
news_fetcher = FinanceDataFetcher()
vector_db = FaissVectorStore()

llm_generator = RAGGenerator()
# Khai báo model cho đầu vào của API hỏi đáp
class QueryRequest(BaseModel):
    query: str
    ticker: str

@app.get("/health", tags=["System"])
def health_check():
    return {"status": "ok", "total_vectors": vector_db.index.ntotal}

@app.post("/api/ingest/{ticker}", tags=["Data Pipeline"])
def ingest_news(ticker: str):
    """Bước 1: Cào tin tức của mã cổ phiếu và nhét vào Vector DB"""
    articles = news_fetcher.get_news(ticker)
    if not articles:
        raise HTTPException(status_code=404, detail="Không lấy được tin tức")
    
    # Ném dữ liệu vào não FAISS
    num_added = vector_db.add_articles(articles)
    return {"message": f"Đã cào và Vector hóa thành công {num_added} bài báo của mã {ticker.upper()}"}

@app.post("/api/search", tags=["RAG - Retrieval"], response_model=list[NewsArticle])
def search_news(request: QueryRequest):
    """Bước 2: Tìm kiếm ngữ nghĩa (Semantic Search) trong các bài báo đã cào"""
    results = vector_db.search(request.query)
    
    if not results:
        raise HTTPException(status_code=404, detail="Chưa có dữ liệu. Hãy chạy API /ingest trước!")
        
    return results

@app.post("/api/rag/ask", tags=["Full RAG Pipeline"])
def ask_financial_question(request: QueryRequest):
    """
    Luồng RAG hoàn chỉnh:
    1. Tìm kiếm Vector các bài báo liên quan.
    2. Nếu có bài báo, đưa cho LLM tổng hợp câu trả lời.
    """
    # Bước 1: Retrieval (Tìm kiếm bài báo)
    relevant_articles = vector_db.search(request.query)
    
    if not relevant_articles:
        return {"answer": "Chưa có dữ liệu bài báo trong Vector DB. Hãy chạy API /ingest trước."}
        
    # Bước 2: Generation (Sinh câu trả lời với LLM)
    final_answer = llm_generator.generate_answer(
        query=request.query, 
        retrieved_articles=relevant_articles
    )
    
    return {
        "query": request.query,
        "answer": final_answer,
        "sources": [art.title for art in relevant_articles] # Trích xuất nguồn để tăng độ tin cậy
    }