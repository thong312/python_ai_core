# 📚 Financial RAG API - Tóm Tắt Kiến Thức Phỏng Vấn (Concise Edition)

## 🎯 Dự Án (1 câu)
Xây dựng hệ thống AI tìm kiếm tin tức tài chính và trả lời câu hỏi: **Retrieve (Yahoo Finance) → Embed (Vector) → Store (FAISS) → Generate (Gemini AI)**

---

# ✨ NHỮNG KIẾN THỨC CHÍNH CÓ THỂ HỌC ĐƯỢC

## 🏗️ **OOP - TRỌNG TÂM PHỎNG VẤN**

### 1. **Class & Constructor - Khởi tạo State**
```python
class FinanceDataFetcher:
    def __init__(self):
        self.max_articles = 5  # Instance variable
    
    def get_news(self, ticker: str) -> list[NewsArticle]:
        pass

class FaissVectorStore:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = faiss.IndexFlatL2(384)
        self.metadata_store = {}
        self.current_id = 0
        
        # 🔥 QUAN TRỌNG: Khởi tạo đường dẫn files
        self.data_dir = os.path.join(os.path.dirname(__file__), '...', 'data')
        os.makedirs(self.data_dir, exist_ok=True)  # Tự tạo folder nếu chưa có
        self.index_path = os.path.join(self.data_dir, 'faiss_index.bin')
        self.meta_path = os.path.join(self.data_dir, 'metadata.pkl')
```
- **Học**: Constructor khởi tạo ALL state cần thiết (variables, paths, resources)
- **Bug Fix**: Quên khởi tạo `self.index_path` → AttributeError khi lưu file
- **Lesson**: Luôn khởi tạo tất cả attributes trong `__init__`, tránh NoneType errors

### 2. **Encapsulation (Đóng Gói) - Hide Implementation**
```python
class FaissVectorStore:
    # ❌ PRIVATE/INTERNAL (Người dùng không cần biết)
    self.metadata_store = {}      # Dictionary lưu metadata
    self.current_id = 0           # Counter nội bộ
    self.index_path = '...'       # Chi tiết lưu file
    
    # ✅ PUBLIC (Giao diện công khai)
    def add_articles(self, articles: list[NewsArticle]) -> int:
        # TỰ XỬ LÝ: encode text → add to FAISS → save to disk
        # Người dùng chỉ cần: input + output
    
    def search(self, query: str) -> list[NewsArticle]:
        # TỰ XỬ LÝ: encode query → FAISS search → unpack metadata
```
- **Lợi Ích**: User chỉ gọi `search("buy AAPL")` mà không cần hiểu lằng nhằng bên trong
- **Maintain dễ**: Thay đổi cách lưu file từ pickle → JSON không ảnh hưởng caller

### 3. **Composition (Thành Phần) - HAS-A quan hệ**
```python
class FaissVectorStore:
    def __init__(self):
        self.model = SentenceTransformer(...)    # 🔹 Has-A Component 1
        self.index = faiss.IndexFlatL2(...)      # 🔹 Has-A Component 2
        self.metadata_store = {}                  # 🔹 Has-A Component 3
        
# App sử dụng Composition:
app = FastAPI()
news_fetcher = FinanceDataFetcher()    # Instance A
vector_db = FaissVectorStore()         # Instance B
llm_generator = RAGGenerator()         # Instance C

articles = news_fetcher.get_news("AAPL")  # Sử dụng A
vector_db.add_articles(articles)           # Sử dụng B
answer = llm_generator.generate_answer()   # Sử dụng C
```
- **Học**: Composition ưu tiên hơn Inheritance (flexibility)
- **Benefit**: Không cần class hierarchy phức tạp
- **Lợi Ích**: Flexible hơn Inheritance, tái sử dụng code dễ dàng

### 4. **Instance Variables vs Class Variables**
```python
# ✅ Instance variables (ĐÚNG - riêng mỗi object)
def __init__(self):
    self.max_articles = 5

# ❌ Class variables (SAI - chung cho tất cả)
class FinanceDataFetcher:
    max_articles = 5  # Shared across all instances!
```
- **Học**: Instance vars tốt hơn vì không gây side effects

---

## 🐍 **PYTHON - NHỮNG KỸ THUẬT TRỌNG TÂM**

### 1. **Type Hints (Gợi ý kiểu dữ liệu)**
```python
def get_news(self, ticker: str) -> list[NewsArticle]:
    """Rõ ràng: ticker là str, trả về list[NewsArticle]"""
    pass

# So sánh:
# ❌ def get_news(ticker): # ???
# ✅ def get_news(ticker: str) -> list[NewsArticle]: # Rõ ràng
```
- **Học**: Type hints = Self-documenting code, IDE gợi ý tốt
- **Các Kiểu**: `str`, `int`, `list[T]`, `Optional[T]`, `Union[T1, T2]`

### 2. **Exception Handling (Try-Catch)**
```python
try:
    pub_date = datetime.strptime(pub_date_str, "%Y-%m-%dT%H:%M:%SZ")
except ValueError:
    pub_date = datetime.now()  # Fallback - không crash
except Exception as e:
    print(f"Lỗi: {e}")
    return []
```
- **Học**: Chương trình không crash, xử lý gracefully
- **Pattern**: Try specific errors, then general, always have fallback
- **Real World**: 404 errors, API timeouts, invalid data formats

### 3. **File I/O & Serialization**
```python
# 📝 Lưu file:
os.makedirs(self.data_dir, exist_ok=True)  # Tạo folder nếu chưa có
faiss.write_index(self.index, self.index_path)  # Binary file
with open(self.meta_path, 'wb') as f:
    pickle.dump(self.metadata_store, f)  # Serialize dict to file

# 📖 Đọc file:
with open(self.meta_path, 'rb') as f:
    loaded_data = pickle.load(f)  # Deserialize
```
- **Học**: `os.path.join()` xử lý paths an toàn
- **Pickle**: Lưu Python objects trực tiếp (easy nhưng không portable)
- **Security**: Chỉ load pickle từ trusted sources!

### 4. **Dictionary Operations**
```python
# ❌ Nguy hiểm (KeyError nếu key không tồn tại)
title = news_content['title']

# ✅ An toàn
title = news_content.get('title', 'Default')

# Duyệt
for key, value in metadata_store.items():
    print(f"{key}: {value}")

# Check existence
if 'key' in data:
    pass
```
- **Học**: Dùng `.get()` thay vì `[]`, check `in` trước khi access

### 5. **List Comprehension**
```python
# ❌ Cũ
texts = []
for art in articles:
    texts.append(f"{art.title}. {art.content}")

# ✅ Mới
texts = [f"{art.title}. {art.content}" for art in articles]
```
- **Học**: Ngắn gọn, Pythonic, nhanh hơn

---

## 🏛️ **DESIGN PATTERNS & ARCHITECTURE**

### 1. **Service Layer Pattern**
```
📋 FinanceDataFetcher     →   📦 NewsArticle Model   →   🧠 FaissVectorStore   →   💬 RAGGenerator
  (Data Fetching)              (Data Structure)           (Storage & Search)       (Response Generation)
   ↓ Yahoo Finance                                         ↓ FAISS library          ↓ Gemini API
```
- **Học**: Mỗi class có 1 trách nhiệm (Single Responsibility Principle)
- **Benefit**: Code tổ chức, dễ test, dễ maintain

### 2. **Dependency Injection (DI)**
```python
# ❌ Bad - Hard-coded dependencies
class RAGGenerator:
    def __init__(self):
        self.vector_db = FaissVectorStore()  # Tightly coupled

# ✅ Good - Inject từ ngoài
def ask_question(query, vector_db, llm_generator):
    results = vector_db.search(query)
    answer = llm_generator.generate_answer(query, results)
    return answer
```
- **Học**: Loose coupling = Easier testing & refactoring

### 3. **Pydantic Model (Data Validation)**
```python
class NewsArticle(BaseModel):
    id: Optional[int] = None
    ticker: str                              # REQUIRED
    title: str = Field(..., min_length=10)   # VALIDATE
    content: str
    published_date: datetime = Field(default_factory=datetime.now)
```
- **Học**: Automatic validation, type checking, Documentation
- **Benefit**: Garbage in = validation error (không garbage out)

---

## 🔌 **API & REST CONCEPTS**

### 1. **HTTP Endpoints (RESTful)**
```python
@app.post("/api/ingest/{ticker}")
def ingest_news(ticker: str):
    """POST = Create/Modify action"""
    articles = news_fetcher.get_news(ticker)
    vector_db.add_articles(articles)

@app.post("/api/search", response_model=list[NewsArticle])
def search_news(request: QueryRequest):
    """Response type specified → automatic validation"""
    results = vector_db.search(request.query)
    return results  # FastAPI auto-serializes to JSON

@app.get("/health")
def health_check():
    """GET = Read-only, Status check"""
    return {"status": "ok"}
```
- **Học**: POST for state changes, GET for reads
- **Status Codes**: 200 (ok), 404 (not found), 500 (error)
- **Validation**: Type hints auto-validate payload

### 2. **Error Handling in API**
```python
from fastapi import HTTPException

if not articles:
    raise HTTPException(
        status_code=404, 
        detail="Không lấy được tin tức"
    )
```
- **Học**: Proper HTTP status codes signal client correctly

---

## 🔍 **VECTOR DB & NLP CONCEPTS**

### 1. **Embeddings (Vector Representation)**
```python
# Text → Vector (384 dimensions)
embeddings = self.model.encode(texts_to_embed)  # Output: (n_texts, 384)

# Sử dụng: all-MiniLM-L6-v2 (siêu nhỏ, chuẩn)
# Output: 384 dimensions vector
```
- **Học**: Text được convert thành numbers để máy hiểu
- **Semantic**: Vector gần nhau = Semantic similarity
- **Keyword vs Semantic**: "bank" (keyword) ≠ ngân hàng (semantic)

### 2. **FAISS Index**
```python
self.index = faiss.IndexFlatL2(dimension=384)
self.index.add(vectors)           # Thêm vectors
distances, indices = self.index.search(query_vector, top_k=3)
```
- **Học**: Efficient similarity search (L2 distance)
- **Metadata**: Lưu riêng (id → article mapping)

### 3. **RAG Pipeline**
```
User Question → [1. RETRIEVE]  → [2. RERANK]  → [3. GENERATE]  → Final Answer
                 (vector search)   (optional)     (with LLM)
```
- **Retrieve**: Find relevant docs using similarity
- **Generate**: LLM synthesizes answer from retrieved docs
- **Benefit**: Answer based on facts (not hallucination)

---

## 💡 **KEY TAKEAWAYS FOR INTERVIEW**

| Khái Niệm | Ứng Dụng | Lợi Ích |
|-----------|---------|--------|
| **OOP + Class** | Organize code into components | Maintainable, reusable |
| **Encapsulation** | Hide complex details | Easy to use, flexible to change |
| **Composition** | Combine multiple classes | Better than inheritance |
| **Type Hints** | `def func(x: str) -> int:` | Self-documenting, IDE support |
| **Exception Handling** | Try-except gracefully | No crashes, better UX |
| **Pydantic Models** | Validate data automatically | No invalid data enters system |
| **Service Layer** | Each class = one responsibility | Testable, maintainable |
| **FAISS** | Fast vector similarity search | Real-time retrieval |
| **RAG** | Retrieve + Generate | Factual, hallucination-free answers |

---

## 🎯 **Phỏng Vấn: Câu Hỏi Dự Kiến & Trả Lời**

### Q: "Tại sao cần khởi tạo `self.index_path` trong `__init__`?"
**A**: Vì sau này `add_articles()` sử dụng `self.index_path` để lưu file. Nếu quên khởi tạo trong constructor → AttributeError runtime. **Best Practice**: Tất cả attributes phải khởi tạo trong `__init__`, đảm bảo object luôn ở state hợp lệ.

### Q: "Composition vs Inheritance, chọn cái nào?"
**A**: Dự án dùng **Composition** (FaissVectorStore gồm nhiều components). Ưu điểm:
- Flexible: Thay đổi component dễ
- No hierarchy: Không phức tạp
- Reusable: Components dùng ở nhiều chỗ

### Q: "FAISS vs SQL database?"
**A**: 
- **FAISS**: Vector similarity (semantic), real-time, in-memory → nhanh nhất
- **SQL**: Structured queries, persistent, transactions → traditional
- **RAG**: Need semantic search → FAISS

### Q: "Làm sao tránh hallucination từ LLM?"
**A**: RAG approach! 
1. Retrieve relevant docs từ FAISS
2. Inject context vào system prompt: "Answer based ONLY on context"
3. LLM output tự bound được vào facts

### 5. **Default Parameters**
```python
def search(self, query: str, top_k: int = 3) -> list[NewsArticle]:
    # Nếu không truyền top_k, dùng 3
    distances, indices = self.index.search(query_vector, top_k)

# Các cách gọi:
vector_db.search("query")           # top_k = 3 (default)
vector_db.search("query", top_k=5)  # top_k = 5 (override)
```
- **Học**: Parameter mặc định làm hàm linh hoạt hơn

### 6. **F-Strings**
```python
# ✅ Modern (Python 3.6+)
print(f"Đang kéo tin tức mã: {ticker}")

# ❌ Cũ
print("Đang kéo tin tức mã: " + ticker)
print("Đang kéo tin tức mã: {}".format(ticker))
```
- **Học**: F-strings sạch sẽ, dễ đọc

### 7. **Environment Variables (.env)**
```python
from dotenv import load_dotenv
import os

load_dotenv()  # Load từ .env file
api_key = os.getenv("GOOGLE_API_KEY")  # Lấy API key
```
- **Học**: Không hard-code sensitive data, dùng environment variables

---

## 📦 **FRAMEWORK & LIBRARY - NHỮNG ĐIỂM TỪ**

| Framework | Dùng | Học Được |
|-----------|------|----------|
| **Pydantic** | Validate data | Type checking, auto JSON parsing, constraints (min_length, etc) |
| **FastAPI** | Build REST API | Decorators (@app.post), path params, automatic Swagger docs |
| **Sentence Transformers** | Text → Vector | How embedding works, semantic similarity |
| **FAISS** | Vector search | Index creation, similarity search, mapping metadata |
| **Yfinance** | Get stock news | API integration, JSON parsing, error handling |
| **Google GenAI** | LLM integration | System prompts, generation config (temperature), hallucination prevention |

### **Gemini AI Integration** (NEW!)
```python
class RAGGenerator:
    def __init__(self):
        api_key = os.getenv("GOOGLE_API_KEY")
        genai.configure(api_key=api_key)
        
        system_prompt = """Bạn là chuyên gia tài chính...
        QUY TẮC: Chỉ trả lời dựa trên ngữ cảnh được cấp"""
        
        self.model = genai.GenerativeModel(
            model_name='gemini-2.5-flash',
            system_instruction=system_prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.2  # Low temp = tuân thủ prompt
            )
        )
    
    def generate_answer(self, query: str, retrieved_articles: list) -> str:
        context_text = "\n\n".join(
            [f"- Tiêu đề: {art.title}\n- Nội dung: {art.content}" 
             for art in retrieved_articles]
        )
        prompt = f"NGỮ CẢNH:\n{context_text}\n\nCÂU HỎI:\n{query}"
        response = self.model.generate_content(prompt)
        return response.text
```
- **Học**: 
  - System prompts để guide AI behavior
  - Temperature để kiểm soát creativity
  - Context-grounded generation để tránh hallucination

---

## 🎯 **DESIGN PATTERN & BEST PRACTICES**

### 1. **Separation of Concerns**
```
models/          # Data structure
  └─ news.py     # NewsArticle model

services/        # Business logic
  ├─ fetcher.py  # Fetch data
  ├─ vector_store.py  # Vector management
  └─ generator.py  # AI generation

main.py          # API endpoints
```
- **Học**: Mỗi file 1 trách nhiệm = dễ test, maintain, scale

### 2. **Global Instances (Singleton Pattern)**
```python
# Initialize models ONCE (expensive operation)
news_fetcher = FinanceDataFetcher()  # 1 instance toàn bộ app
vector_db = FaissVectorStore()
rag_generator = RAGGenerator()

@app.post("/api/ingest/{ticker}")
def ingest_news(ticker: str):
    articles = news_fetcher.get_news(ticker)      # Reuse
    vector_db.add_articles(articles)              # Reuse
```
- **Học**: Tránh re-initialize expensive objects (models, databases)

### 3. **Defensive Programming**
```python
# Check input
if not ticker:
    return []

# Try-catch risky operations
try:
    pub_date = datetime.strptime(...)
except ValueError:
    pub_date = datetime.now()  # Fallback

# Fallback values
content = summary or title  # Use title if summary empty

# Raise meaningful errors
if not articles:
    raise HTTPException(status_code=404, detail="No data")
```
- **Học**: Chương trình robust, xử lý edge cases

---

## 🔄 **RAG PIPELINE - HOÀN CHỈNH**

```
Step 1: RETRIEVE
├─ User query
└─ Vector DB search →  Top-k articles

Step 2: AUGMENT
├─ Format retrieved articles as context
└─ Combine with user query

Step 3: GENERATE
├─ Pass to Gemini AI with system prompt
└─ AI returns answer grounded in context

Result: Context-grounded, no hallucination ✅
```

---

## 📊 **7 KEY CONCEPTS ĐỂ TRẢ LỜI PHỎNG VẤN**

| Concept | Giải Thích Ngắn | Ví Dụ Trong Dự Án |
|---------|-----------------|-------------------|
| **Class & OOP** | Bản thiết kế tạo object với data & behavior | NewsArticle, FinanceDataFetcher, FaissVectorStore, RAGGenerator |
| **Encapsulation** | Ẩn chi tiết nội bộ, công khai interface | `add_articles()` & `search()` ẩn `metadata_store` |
| **Composition** | Class xây từ component nhỏ hơn | FaissVectorStore dùng SentenceTransformer + FAISS |
| **Type Hints** | Gợi ý kiểu data = self-documenting | `def get_news(ticker: str) -> list[NewsArticle]` |
| **Exception Handling** | Graceful error = không crash | Fallback ngày khi parse lỗi |
| **API Design** | REST endpoints với request/response models | GET /health, POST /ingest, POST /search |
| **RAG Pattern** | Retrieve context → Generate grounded answer | Tìm tin tức → Dùng Gemini AI trả lời |

---

## 💡 **CÂU TRÌNH BÀY CHO PHỎNG VẤN**

### **"Bạn đã học được gì từ dự án này?"**

*"Dự án này dạy tôi 3 điều chính:*

1. **OOP Principles**: Cách chia dự án thành các class có trách nhiệm rõ ràng (NewsArticle, Fetcher, VectorStore, Generator). Tôi học được Encapsulation (ẩn `metadata_store`), Composition (FaissVectorStore dùng 3 components khác nhau).

2. **Modern Python**: Type hints để tự documenting, exception handling để robust, list comprehension & dictionary operations để code sạch sẽ, f-strings để dễ đọc, environment variables cho security.

3. **Enterprise Architecture**: RAG pattern (Retrieve → Augment → Generate) để tránh AI hallucination, global instances để tối ưu resource, separation of concerns để dễ test & scale."*

---

## 🚀 **NEXT STEPS ĐỂ DEEPEN KNOWLEDGE**

1. **Inheritance & Polymorphism**: Tạo base service class
2. **Async/Await**: Non-blocking API calls
3. **Unit Testing**: Pytest cho từng class
4. **Deployment**: Docker container hóa
5. **Caching**: Redis layer để tối ưu performance

---

**THẾ LÀ CÁC KIẾN THỨC CHÍNH! Tập trung vào 7 concepts trên khi phỏng vấn.** 🎯
