# 📚 Financial RAG API - Tóm Tắt Kiến Thức Phỏng Vấn

## 🎯 Mục Tiêu Dự Án
Xây dựng hệ thống **Retrieval-Augmented Generation (RAG) hoàn chỉnh** gồm 4 bước:
1. **Retrieve**: Cào tin tức từ Yahoo Finance
2. **Embed**: Chuyển thành Vector qua Sentence Transformer
3. **Store**: Lưu vào FAISS Vector DB
4. **Generate**: Dùng Gemini AI tạo câu trả lời từ ngữ cảnh

---

# 📖 KIẾN THỨC OOP - LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG

## 1️⃣ **CLASS - Lớp (Khái Niệm Cốt Lõi)**

### Định Nghĩa:
Một **Class** là bản thiết kế (blueprint) để tạo ra các đối tượng (objects) với cấu trúc dữ liệu và hành vi giống nhau.

### Ví Dụ Từ Dự Án:

#### A. `NewsArticle` - Model Data Class
```python
class NewsArticle(BaseModel):
    """Định nghĩa cấu trúc của một bài báo tài chính"""
    id: Optional[int] = None
    ticker: str  # Mã cổ phiếu
    title: str   # Tiêu đề
    content: str # Nội dung
    published_date: datetime # Ngày công bố
```

**Học Được:**
- ✅ Dùng `class` để định nghĩa cấu trúc dữ liệu
- ✅ Sử dụng type hints: `str`, `int`, `datetime`
- ✅ Optional: Trường có thể null/None
- ✅ Default values: `None`, `datetime.now()`

---

#### B. `FinanceDataFetcher` - Service Class
```python
class FinanceDataFetcher:
    """Class phụ trách lấy dữ liệu từ Yahoo Finance"""
    
    def __init__(self):
        self.max_articles = 5  # Biến instance
    
    def get_news(self, ticker: str) -> list[NewsArticle]:
        pass
```

**Học Được:**
- ✅ Constructor (`__init__`): Khởi tạo giá trị ban đầu
- ✅ Instance Variable (`self.max_articles`): Dữ liệu riêng của mỗi object
- ✅ Method: Hàm trong class
- ✅ Type hints kết quả: `-> list[NewsArticle]`

---

#### C. `FaissVectorStore` - Complex Service Class
```python
class FaissVectorStore:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.dimension = 384
        self.index = faiss.IndexFlatL2(self.dimension)
        self.metadata_store = {}  # Dictionary để lưu data
        self.current_id = 0
    
    def add_articles(self, articles: list[NewsArticle]):
        pass
    
    def search(self, query: str, top_k: int = 3) -> list[NewsArticle]:
        pass
```

**Học Được:**
- ✅ Manager Class: Quản lý nhiều resource khác nhau
- ✅ Multiple instance variables: Lưu state trạng thái của object
- ✅ Methods với default parameters: `top_k: int = 3`
- ✅ Method overloading concept: Các method có tên khác nhau

---

## 2️⃣ **ENCAPSULATION - Đóng Gói Dữ Liệu**

**Định Nghĩa:** Ẩn các chi tiết bên trong, chỉ công khai interface cần thiết.

### Ví Dụ:
```python
class FaissVectorStore:
    # ❌ PRIVATE - Không nên truy cập trực tiếp từ ngoài
    self.metadata_store = {}      # Lưu data nội bộ
    self.current_id = 0           # Bộ đếm nội bộ
    
    # ✅ PUBLIC - Giao diện công khai
    def add_articles(self, articles: list[NewsArticle]):
        """Người dùng chỉ cần biết: thêm bài báo"""
        # Bên trong tự xử lý: encode, store, increment ID
    
    def search(self, query: str, top_k: int = 3):
        """Người dùng chỉ cần: truyền câu hỏi, lấy kết quả"""
        # Bên trong tự xử lý: encode query, search FAISS, unpack metadata
```

**Lợi Ích:**
- 🎯 Users chỉ quan tâm đầu vào/đầu ra
- 🔐 Bên trong có thể thay đổi mà không ảnh hưởng người dùng
- 🛡️ Ngăn chặn sử dụng sai

---

## 3️⃣ **COMPOSITION - Sáng Tạo Bằng Thành Phần**

**Định Nghĩa:** Một class lớn được xây dựng từ các class nhỏ hơn (has-a relationship).

### Ví Dụ:
```python
# class A
class FaissVectorStore:
    def __init__(self):
        self.model = SentenceTransformer(...)  # 🔹 Composition 1
        self.index = faiss.IndexFlatL2(...)    # 🔹 Composition 2
        self.metadata_store = {}                # 🔹 Composition 3

# class B
class FinanceDataFetcher:
    def __init__(self):
        self.max_articles = 5

# FastAPI app sử dụng cả 2
app = FastAPI()
news_fetcher = FinanceDataFetcher()  # 🔹 Object A
vector_db = FaissVectorStore()        # 🔹 Object B

@app.post("/api/ingest/{ticker}")
def ingest_news(ticker: str):
    articles = news_fetcher.get_news(ticker)  # Sử dụng A
    vector_db.add_articles(articles)           # Sử dụng B
```

**Học Được:**
- ✅ Một class sử dụng instances của class khác
- ✅ Kết hợp nhiều functionality từ các object khác
- ✅ Flexible hơn inheritance

---

## 4️⃣ **STATIC/CLASS vs INSTANCE VARIABLES**

```python
class FinanceDataFetcher:
    max_articles = 5  # ❌ Class variable (chung cho tất cả instance)
    
    def __init__(self):
        self.max_articles = 5  # ✅ Instance variable (riêng mỗi object)

fetcher1 = FinanceDataFetcher()
fetcher2 = FinanceDataFetcher()

# Nếu dùng class variable:
FinanceDataFetcher.max_articles = 10  # Ảnh hưởng cả fetcher1 và fetcher2

# Nếu dùng instance variable:
fetcher1.max_articles = 10  # Chỉ ảnh hưởng fetcher1
fetcher2.max_articles = 5   # fetcher2 vẫn giữ giá trị cũ
```

---

## 5️⃣ **METHOD TYPES: Instance, Class, Static**

```python
class Example:
    # 1️⃣ INSTANCE METHOD (thường dùng nhất)
    def instance_method(self):
        """Có thể truy cập self (dữ liệu của object)"""
        return self.example_var

    # 2️⃣ CLASS METHOD
    @classmethod
    def class_method(cls):
        """Nhận class thay vì instance"""
        return cls.__name__

    # 3️⃣ STATIC METHOD
    @staticmethod
    def static_method():
        """Không cần self hay cls, như một hàm bình thường"""
        return "Không phụ thuộc object"

# Gọi:
obj = Example()
obj.instance_method()           # ✅ Dùng object
Example.class_method()          # ✅ Dùng class
Example.static_method()         # ✅ Dùng class
obj.static_method()             # ✅ Cũng được nhưng không hay
```

**Trong Dự Án:**
- Toàn bộ dùng **Instance Methods** vì chúng quản lý dữ liệu của object

---

# 📗 KIẾN THỨC PYTHON NÂNG CAO

## 1️⃣ **TYPE HINTS - Gợi Ý Kiểu Dữ Liệu**

**Tác Dụng:** Code tự documenting, IDE tự gợi ý, tránh bug

### Ví Dụ Từ Dự Án:
```python
# ❌ Không có type hints (khó maintain)
def get_news(ticker):
    pass

# ✅ Có type hints (rõ ràng, dễ hiểu)
def get_news(self, ticker: str) -> list[NewsArticle]:
    """
    ticker: Chuỗi mã cổ phiếu (VD: 'AAPL')
    return: Danh sách object NewsArticle
    """
    pass
```

### Các Kiểu Type Hint Phổ Biến:
```python
from typing import Optional, List, Dict, Tuple, Union

# Kiểu cơ bản
name: str = "Python"
age: int = 25
price: float = 99.99
is_active: bool = True

# Collection
stocks: list[str] = ['FPT', 'VCB', 'HPG']
article_dict: Dict[str, str] = {'title': '...', 'content': '...'}
coordinates: Tuple[float, float] = (10.5, 20.3)

# Optional - Có thể None
optional_id: Optional[int] = None  # hoặc int | None (Python 3.10+)

# Union - Một trong nhiều loại
result: Union[str, int] = "success"  # hoặc str | int (Python 3.10+)

# Callable - Hàm
callback: Callable[[str], int] = lambda x: len(x)
```

---

## 2️⃣ **EXCEPTION HANDLING - Xử Lý Lỗi**

**Tác Dụng:** Chương trình không crash, xử lý gracefully

### Ví Dụ Từ Dự Án:
```python
# app/services/fetcher.py
def get_news(self, ticker: str) -> list[NewsArticle]:
    try:
        print(f"Đang kéo tin tức cho mã: {ticker}...")
        stock = yf.Ticker(ticker)
        raw_news = stock.news
        
        # Xử lý dữ liệu...
        
        return articles
        
    except ValueError:
        """Lỗi định dạng ngày"""
        pub_date = datetime.now()  # Fallback
        
    except Exception as e:
        """Bắt tất cả lỗi khác"""
        print(f"Lỗi khi lấy tin tức mã {ticker}: {e}")
        return []

# app/main.py
@app.post("/api/ingest/{ticker}")
def ingest_news(ticker: str):
    articles = news_fetcher.get_news(ticker)
    if not articles:
        raise HTTPException(status_code=404, detail="Không lấy được tin tức")
    
    num_added = vector_db.add_articles(articles)
    return {"message": f"Đã cào {num_added} bài báo"}
```

### Cấu Trúc:
```python
try:
    # Code bình thường
    result = risky_operation()
except SpecificError as e:
    # Xử lý lỗi cụ thể
    print(f"Lỗi: {e}")
except Exception as e:
    # Bắt lỗi chung
    print(f"Lỗi lạ: {e}")
else:
    # Chạy nếu không có exception
    print("Thành công!")
finally:
    # Luôn luôn chạy
    cleanup()
```

---

## 3️⃣ **LIST COMPREHENSION & Dictionary Access**

**Tác Dụng:** Code ngắn gọn, hiệu năng cao

### Ví Dụ Từ Dự Án:

#### A. List Comprehension
```python
# app/services/vector_store.py

# Cách 1: Loop thường
texts_to_embed = []
for art in articles:
    text = f"{art.title}. {art.content}"
    texts_to_embed.append(text)

# ✅ Cách 2: List Comprehension (ngắn hơn, nhanh hơn)
texts_to_embed = [f"{art.title}. {art.content}" for art in articles]

# Với điều kiện
long_articles = [art for art in articles if len(art.content) > 100]

# Lồng nhau
numbers = [x*2 for x in range(5) if x % 2 == 0]  # [0, 4, 8]
```

#### B. Dictionary Access & .get()
```python
# app/services/fetcher.py

news_content = item.get('content', {})           # Lấy 'content', nếu không có trả {}
title = news_content.get('title', 'Không có')    # Lấy 'title', nếu không có trả 'Không có'
summary = news_content.get('summary', '')        # Lấy 'summary', nếu không có trả ''

# ❌ Cách cũ (dễ crash nếu key không tồn tại)
title = news_content['title']  # KeyError nếu 'title' không tồn tại

# ✅ Cách mới (.get() an toàn hơn)
title = news_content.get('title', 'Default')
```

---

## 4️⃣ **DEFAULT PARAMETERS**

**Tác Dụng:** Tham số mặc định, gọi hàm linh hoạt

```python
# app/services/vector_store.py
def search(self, query: str, top_k: int = 3) -> list[NewsArticle]:
    """
    query: Câu hỏi (bắt buộc)
    top_k: Số kết quả (mặc định 3)
    """
    # Sử dụng top_k
    distances, indices = self.index.search(query_vector, top_k)

# Các cách gọi:
results = vector_db.search("Doanh thu tăng")           # top_k = 3 (default)
results = vector_db.search("Doanh thu tăng", top_k=5)  # top_k = 5 (override)
results = vector_db.search("Doanh thu tăng", 5)        # top_k = 5 (positional)
```

---

## 5️⃣ **SLICING - Cắt Danh Sách**

```python
# app/services/fetcher.py
raw_news = stock.news
articles = []
for item in raw_news[:self.max_articles]:  # ✅ Lấy 5 phần tử đầu
    # Process...

# Các kỹ thuật slicing:
lst = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

lst[:5]      # [0, 1, 2, 3, 4]        - Lấy 5 phần tử đầu
lst[5:]      # [5, 6, 7, 8, 9]        - Lấy từ phần tử thứ 5 trở đi
lst[::2]     # [0, 2, 4, 6, 8]        - Lấy cách 1 phần tử
lst[::-1]    # [9, 8, 7, 6, 5, 4, ...]- Đảo ngược danh sách
lst[1:5:2]   # [1, 3]                 - Từ 1 đến 5, cách 2
```

---

## 6️⃣ **F-STRINGS - String Formatting**

**Tác Dụng:** Nội suy biến vào string một cách sạch sẽ

```python
# app/services/fetcher.py
ticker = "FPT"

# ❌ Cách cũ
print("Đang kéo tin tức cho mã: " + ticker)
print("Đang kéo tin tức cho mã: {}".format(ticker))

# ✅ F-string (Python 3.6+)
print(f"Đang kéo tin tức cho mã: {ticker}")
print(f"Lỗi khi lấy tin tức mã {ticker}: {error_msg}")

# Với expression
max_articles = 5
print(f"Lấy tối đa {max_articles * 2} bài báo")

# Với method call
article_list = ["A", "B", "C"]
print(f"Tổng {len(article_list)} bài báo")
```

---

## 7️⃣ **WORKING WITH DATETIME**

```python
from datetime import datetime

# app/services/fetcher.py
pub_date_str = "2026-03-31T21:33:46Z"

# Parse string thành datetime
try:
    pub_date = datetime.strptime(pub_date_str, "%Y-%m-%dT%H:%M:%SZ")
except ValueError:
    pub_date = datetime.now()  # Fallback

# Format datetime thànhstring
formatted = pub_date.strftime("%d/%m/%Y %H:%M")  # "31/03/2026 21:33"

# Default factory
published_date: datetime = Field(default_factory=datetime.now)
# Mỗi lần tạo object mà không truyền published_date, sẽ gọi datetime.now()
```

---

## 8️⃣ **ITERATION & ENUMERATION**

```python
# app/services/fetcher.py
articles = []
for item in raw_news[:self.max_articles]:  # Simple iteration
    article = NewsArticle(...)
    articles.append(article)

# app/services/vector_store.py
results = []
for i in indices[0]:  # Iteration qua indices
    if i != -1 and i in self.metadata_store:
        results.append(self.metadata_store[i])

# Với enumerate (lấy cả index)
for index, article in enumerate(articles):
    print(f"Article {index}: {article.title}")

# Với dictionary iteration
for key, value in self.metadata_store.items():
    print(f"ID {key}: {value}")
```

---

## 9️⃣ **DICTIONARY AS DATA STORE**

```python
# app/services/vector_store.py

# Khởi tạo
self.metadata_store = {}        # Dictionary rỗng
self.current_id = 0

# Lưu dữ liệu (key-value pairs)
for article in articles:
    self.metadata_store[self.current_id] = article  # Key: ID, Value: Article
    self.current_id += 1

# Truy cập
article = self.metadata_store[5]  # ❌ Crash nếu ID 5 không tồn tại

# An toàn
article = self.metadata_store.get(5)  # Trả None nếu không tồn tại
article = self.metadata_store.get(5, default_value)  # Trả default nếu không tồn tại

# Check existence
if 5 in self.metadata_store:
    article = self.metadata_store[5]

# Duyệt
for id, article in self.metadata_store.items():
    print(f"ID: {id}, Title: {article.title}")
```

---

## 🔟 **CONDITIONAL EXPRESSION (Ternary Operator)**

```python
# app/services/fetcher.py
# Fallback khi summary trống
content = summary or title

# ❌ Cách cũ
if summary:
    content = summary
else:
    content = title

# ✅ Cách mới (ternary)
content = summary if summary else title

# Hoặc dùng `or` operator
content = summary or title  # Nếu summary rỗng/None/False, dùng title
```

---

## 1️⃣1️⃣ **WORKING WITH OPTIONAL & NONE**

```python
from typing import Optional

# app/models/news.py
class NewsArticle(BaseModel):
    id: Optional[int] = None  # Có thể int hoặc None
    ticker: str               # Bắt buộc phải có

# Kiểm tra None
if article.id is None:
    print("ID chưa được set")

if article.id is not None:
    print(f"ID: {article.id}")

# Python 3.10+ syntax
if article.id is None:
    # hoặc
    id: int | None = None
```

---

# 🛠️ KIẾN THỨC FRAMEWORK & LIBRARY

## 1️⃣ **PYDANTIC - Data Validation**

```python
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class NewsArticle(BaseModel):
    # 🔹 Bắt buộc
    ticker: str = Field(..., description="Mã cổ phiếu")
    title: str = Field(..., min_length=10, description="Tiêu đề (tối thiểu 10 ký tự)")
    content: str = Field(..., description="Nội dung")
    
    # 🔹 Optional
    id: Optional[int] = None
    
    # 🔹 Có default value
    published_date: datetime = Field(default_factory=datetime.now)
    
    # 🔹 Config
    class Config:
        json_schema_extra = {
            "example": {
                "ticker": "FPT",
                "title": "Doanh thu công nghệ tăng vọt",
                "content": "Chi tiết...",
            }
        }

# Sử dụng
article = NewsArticle(
    ticker="FPT",
    title="Tin tức dài hơn 10 ký tự",
    content="Nội dung chi tiết"
)

# Pydantic tự validate:
# ✅ title phải >= 10 ký tự
# ✅ ticker phải là string
# ✅ Tự convert datetime nếu truyền string

# HTTPException - FastAPI error handling
from fastapi import HTTPException

if not articles:
    raise HTTPException(
        status_code=404,
        detail="Không lấy được tin tức"
    )
```

---

## 2️⃣ **FASTAPI - Web Framework**

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Financial RAG API with FAISS")

# 🔹 GET request
@app.get("/health", tags=["System"])
def health_check():
    return {"status": "ok"}

# 🔹 POST request với path parameter
@app.post("/api/ingest/{ticker}", tags=["Data Pipeline"])
def ingest_news(ticker: str):
    """ticker: Path parameter"""
    return {"message": f"Ingested {ticker}"}

# 🔹 POST request với body request
class QueryRequest(BaseModel):
    query: str
    ticker: str

@app.post("/api/search", response_model=list[NewsArticle])
def search_news(request: QueryRequest):
    """Tự động convert JSON body thành QueryRequest object"""
    return []

# Tự động generate Swagger UI: http://localhost:8000/docs
# Tự động generate ReDoc: http://localhost:8000/redoc
```

---

## 3️⃣ **SENTENCE TRANSFORMERS - Embedding Model**

```python
from sentence_transformers import SentenceTransformer

# Tải model (lần đầu download từ HuggingFace)
model = SentenceTransformer('all-MiniLM-L6-v2')

# Biến text thành vector (384 chiều)
texts = ["Doanh thu tăng", "Lợi nhuận giảm"]
embeddings = model.encode(texts)  # numpy array shape (2, 384)

# Từ vector để so sánh ngữ nghĩa
query_embedding = model.encode("Doanh thu")  # (1, 384)
```

---

## 4️⃣ **FAISS - Vector Search**

```python
import faiss
import numpy as np

# Khởi tạo index (lưu vector, tìm kiếm nhanh)
dimension = 384
index = faiss.IndexFlatL2(dimension)  # L2 distance (Euclidean)
# Các cách khác: IndexFlatIP (dot product), IndexIVFFlat (approximate)

# Thêm vectors (phải float32)
vectors = np.random.random((100, 384)).astype('float32')
index.add(vectors)

# Tìm kiếm
query = np.random.random((1, 384)).astype('float32')
distances, indices = index.search(query, k=3)
# distances: khoảng cách đến 3 vector gần nhất
# indices: ID của 3 vector đó (-1 nếu không tìm thấy)

# Lưu metadata ngoài
metadata_store = {0: "Article 1", 1: "Article 2"}
for i in indices[0]:
    if i != -1:
        print(metadata_store[i])
```

---

## 5️⃣ **YFINANCE - Financial Data**

```python
import yfinance as yf

# Tải dữ liệu cổ phiếu
ticker_obj = yf.Ticker("FPT")

# Lấy tin tức
news = ticker_obj.news  # Danh sách dict

for item in news[:5]:
    content = item.get('content', {})
    title = content.get('title', 'N/A')
    summary = content.get('summary', '')
    pub_date = content.get('pubDate', '')  # "2026-03-31T21:33:46Z"
```

---

# 🎨 DESIGN PATTERNS & BEST PRACTICES

## 1️⃣ **GLOBAL INSTANCES (Singleton-like)**

```python
# app/main.py

# Khởi tạo 1 lần duy nhất
news_fetcher = FinanceDataFetcher()
vector_db = FaissVectorStore()

# Sử dụng ở nhiều endpoint
@app.post("/api/ingest/{ticker}")
def ingest_news(ticker: str):
    articles = news_fetcher.get_news(ticker)  # Dùng global instance
    vector_db.add_articles(articles)

@app.post("/api/search")
def search_news(request: QueryRequest):
    results = vector_db.search(request.query)  # Dùng global instance
```

**Ưu điểm:**
- ✅ Tiết kiệm memory (chỉ 1 instance)
- ✅ State được chia sẻ giữa các endpoint
- ✅ Không cần khởi tạo lại model từ dầu

---

## 2️⃣ **SEPARATION OF CONCERNS**

```
models/          # Dữ liệu
  └─ news.py     # Định nghĩa NewsArticle

services/        # Logic
  ├─ fetcher.py  # Lấy dữ liệu
  └─ vector_store.py  # Xử lý vector

main.py          # API endpoint (FastAPI)
```

**Học Được:**
- ✅ Mỗi file có 1 trách nhiệm
- ✅ Dễ test, maintain, scale
- ✅ Tái sử dụng code

---

## 3️⃣ **DEFENSIVE PROGRAMMING**

```python
# app/services/fetcher.py

# ✅ Kiểm tra input
def get_news(self, ticker: str) -> list[NewsArticle]:
    if not ticker:
        return []

# ✅ Try-catch lỗi
try:
    pub_date = datetime.strptime(pub_date_str, "%Y-%m-%dT%H:%M:%SZ")
except ValueError:
    pub_date = datetime.now()  # Fallback

# ✅ Trả về giá trị mặc định nếu không có dữ liệu
article = NewsArticle(
    title=title,
    content=summary or title  # Nếu summary rỗng, dùng title
)

# app/main.py
# ✅ Raise exception cho client
if not articles:
    raise HTTPException(status_code=404, detail="Không lấy được tin tức")
```

---

# 📊 DATA FLOW DIAGRAM

```
┌─────────────────┐
│   FastAPI       │
│   Endpoint      │
└────────┬────────┘
         │ POST /api/ingest/{ticker}
         ▼
┌─────────────────────────────────────┐
│  FinanceDataFetcher.get_news()      │
│  ├─ Gọi yfinance                    │
│  ├─ Parse JSON từ Yahoo             │
│  └─ Convert sang NewsArticle objects│
└────────┬────────────────────────────┘
         │ list[NewsArticle]
         ▼
┌─────────────────────────────────────┐
│  FaissVectorStore.add_articles()    │
│  ├─ Encode text → vectors (384-dim) │
│  ├─ Add vào FAISS index             │
│  ├─ Store metadata (ID → Article)   │
│  └─ Return số bài báo added         │
└────────┬────────────────────────────┘
         │ Success response

┌─────────────────┐
│   FastAPI       │
│   Endpoint      │
└────────┬────────┘
         │ POST /api/search
         ▼
┌─────────────────────────────────────┐
│  FaissVectorStore.search()          │
│  ├─ Encode query → vector (384-dim) │
│  ├─ Search FAISS index              │
│  ├─ Lấy IDs từ result               │
│  ├─ Unpack metadata_store.[ID]      │
│  └─ Return list[NewsArticle]        │
└────────┬────────────────────────────┘
         │ list[NewsArticle]
         ▼
┌─────────────────┐
│  JSON Response  │
│  to Client      │
└─────────────────┘
```

---

# ✅ CHECKLIST KHÁI NIỆM ĐÃ HỌC

### OOP
- [x] Class & Object
- [x] Instance Variables
- [x] Methods (Instance, Class, Static)
- [x] Constructor (`__init__`)
- [x] Encapsulation
- [x] Composition
- [x] Method overloading concept

### Python Advanced
- [x] Type Hints
- [x] Exception Handling (try-except-else-finally)
- [x] List Comprehension
- [x] Dictionary Operations (`.get()`, `.items()`, `in` operator)
- [x] Default Parameters
- [x] List Slicing
- [x] F-Strings
- [x] DateTime Handling
- [x] Iteration & Enumeration
- [x] Conditional Expression
- [x] Optional & None

### Framework/Library
- [x] Pydantic (Data Validation)
- [x] FastAPI (API Development)
- [x] Sentence Transformers (Embeddings)
- [x] FAISS (Vector Search)
- [x] Yfinance (Financial Data)

### Design Pattern
- [x] Singleton-like Pattern
- [x] Separation of Concerns
- [x] Defensive Programming

---

# � BUG FIX & MAJOR LEARNINGS

## 🐛 **CRITICAL BUG: Missing Attribute Initialization**

### The Error:
```
AttributeError: 'FaissVectorStore' object has no attribute 'index_path'
```

### Root Cause:
```python
# ❌ BEFORE - Bug in __init__
class FaissVectorStore:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.dimension = 384
        self.index = faiss.IndexFlatL2(self.dimension)
        self.metadata_store = {}
        self.current_id = 0
        # ❌ Quên khởi tạo self.index_path & self.meta_path!
    
    def add_articles(self, articles: list[NewsArticle]):
        # ...
        faiss.write_index(self.index, self.index_path)  # ❌ Crash ở đây!
```

### The Fix:
```python
# ✅ AFTER - Fixed in __init__
import os  # ← Added import!

class FaissVectorStore:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.dimension = 384
        self.index = faiss.IndexFlatL2(self.dimension)
        self.metadata_store = {}
        self.current_id = 0
        
        # ✅ SOLUTION: Initialize all file paths
        self.data_dir = os.path.join(
            os.path.dirname(__file__), '..', '..', 'data'
        )
        os.makedirs(self.data_dir, exist_ok=True)  # Create folder if needed
        self.index_path = os.path.join(self.data_dir, 'faiss_index.bin')
        self.meta_path = os.path.join(self.data_dir, 'metadata.pkl')
    
    def add_articles(self, articles: list[NewsArticle]):
        # ...
        faiss.write_index(self.index, self.index_path)  # ✅ Works now!
        with open(self.meta_path, 'wb') as f:
            pickle.dump(self.metadata_store, f)  # ✅ Works now!
```

### KEY LESSON: **OBJECT STATE MUST BE FULLY INITIALIZED IN `__init__`**

**Principle**: Every attribute an object uses must be set in constructor.

```python
# ✅ Good style - All attributes initialized
class Example:
    def __init__(self):
        self.config = {}
        self.index = None
        self.data_dir = "/path"
    
    def process(self):
        # All self.* attributes exist guaranteed


# ❌ Bad style - Lazy initialization
class Example:
    def __init__(self):
        pass  # Nothing initialized
    
    def process(self):
        self.config = {}  # Created here - risky!
        self.result = compute()  # Created somewhere else
```

**Why this matters:**
1. 🎯 **Predictability**: Object always in valid state
2. 🔐 **Safety**: No surprise AttributeErrors at runtime
3. 📚 **Documentation**: Reading `__init__` tells you all attributes
4. 🧪 **Testability**: Can verify state after construction

---

## 💾 **FILE I/O & PERSISTENCE LEARNINGS**

### 1. **Path Handling with `os.path`**
```python
import os

# ✅ Cross-platform paths (works on Windows/Mac/Linux)
base_dir = os.path.dirname(__file__)  # Current file's directory
data_dir = os.path.join(base_dir, '..', '..', 'data')  # relative path
os.makedirs(data_dir, exist_ok=True)  # Create folder if doesn't exist

index_path = os.path.join(data_dir, 'faiss_index.bin')
meta_path = os.path.join(data_dir, 'metadata.pkl')

# ❌ Never do this (breaks on Windows)
bad_path = base_dir + "/../data/file.bin"  # ❌ Fails on Windows!

# ✅ Always use os.path.join
good_path = os.path.join(base_dir, '..', 'data', 'file.bin')
```

### 2. **Serialization with Pickle**
```python
import pickle

# Save
metadata = {0: article1, 1: article2, 2: article3}
with open('metadata.pkl', 'wb') as f:  # 'wb' = write binary
    pickle.dump(metadata, f)

# Load
with open('metadata.pkl', 'rb') as f:  # 'rb' = read binary
    loaded_metadata = pickle.load(f)

# ⚠️ Security Note: Only pickle trusted data!
# ✅ For production: Use JSON or structured formats instead
```

### 3. **Context Manager (`with` statement)**
```python
# ✅ Guarantee file closes even if error occurs
with open(self.meta_path, 'wb') as f:
    pickle.dump(self.metadata_store, f)
    # File auto-closes here, even if exception happens

# ❌ Risky - file might not close on error
f = open(self.meta_path, 'wb')
pickle.dump(self.metadata_store, f)
f.close()  # Might not reach if error above
```

---

## 🏛️ **ARCHITECTURE LAYERS**

### Layer 1: Data Models (`models/news.py`)
```python
class NewsArticle(BaseModel):
    """Pure data structure - NO logic"""
    ticker: str
    title: str
    content: str
```
**Purpose**: Define what data looks like, validate it

### Layer 2: Data Access (`services/fetcher.py`)
```python
class FinanceDataFetcher:
    def get_news(self, ticker) -> list[NewsArticle]:
        """Fetch data from external source"""
```
**Purpose**: Retrieve data from external API

### Layer 3: Storage & Search (`services/vector_store.py`)
```python
class FaissVectorStore:
    def add_articles(self, articles) -> int:
        """Store and index data"""
    
    def search(self, query) -> list[NewsArticle]:
        """Retrieve similar articles"""
```
**Purpose**: Store, retrieve, search efficiently

### Layer 4: Generation (`services/generator.py`)
```python
class RAGGenerator:
    def generate_answer(self, query, articles) -> str:
        """Generate response using LLM"""
```
**Purpose**: Synthesize answer from retrieved context

### Layer 5: API/Orchestration (`main.py`)
```python
@app.post("/api/ingest")
def ingest_news():
    """Orchestrate layers"""
    articles = fetcher.get_news()        # Layer 2
    vector_db.add_articles(articles)    # Layer 3

@app.post("/api/rag/ask")
def ask():
    """Full pipeline"""
    articles = vector_db.search()        # Layer 3
    answer = generator.generate_answer() # Layer 4
```
**Purpose**: Combine services into user-facing API

---

## 🎯 **INTERVIEW TALKING POINTS**

### Q: "Tell us about your project structure"
**A**: 
> The project follows a **layered architecture**:
> - **Models layer** for data validation (Pydantic)
> - **Service layer** for core business logic (FinanceDataFetcher, FaissVectorStore)
> - **API layer** for external interface (FastAPI endpoints)
> 
> This separation makes the code testable, maintainable, and each component can be developed independently.

### Q: "How did you handle the AttributeError bug?"
**A**:
> I learned an important lesson: **all attributes must be initialized in `__init__`**. 
> The bug occurred because `self.index_path` was used in `add_articles()` but never initialized in the constructor.
> 
> The fix involved:
> 1. Adding path initialization: `self.index_path = os.path.join(...)`
> 2. Ensuring directory exists: `os.makedirs(self.data_dir, exist_ok=True)`
> 3. Using context managers for safe file I/O
> 
> This is a fundamental OOP principle: **object state must be fully initialized before usage**.

### Q: "Why use FAISS instead of a traditional database?"
**A**:
> - **FAISS**: Optimized for **semantic/vector similarity search** - perfect for RAG
> - **SQL DB**: Great for structured queries, transactions
> 
> In our case, we need to find "semantically similar" articles, not exact matches. FAISS excels at this.

### Q: "How does the RAG pipeline work?"
**A**:
> 1. **Retrieve**: Search FAISS for semantically similar historical articles
> 2. **Augment**: Inject retrieved articles as context into LLM prompt
> 3. **Generate**: LLM synthesizes answer based on provided context
> 
> This prevents hallucination because the LLM is constrained by actual data.

### Q: "What OOP concepts did you apply?"
**A**:
> - **Encapsulation**: Hide FAISS/embedding details, expose simple `search()` interface
> - **Composition**: FaissVectorStore "uses" SentenceTransformer + FAISS (not inheritance)
> - **Single Responsibility**: Each class has one job (Fetch, Store/Search, Generate)
> - **Dependency Injection**: Services passed to endpoints, not hard-coded

---

# �🚀 CÁCH HỌC TIẾP TỤC

1. **Extend code:**
   - Thêm authentication vào FastAPI
   - Persist vector store vào file
   - Thêm caching layer

2. **Deepen OOP:**
   - Inheritance: Tạo base class cho các service khác
   - Abstract Base Class: `from abc import ABC, abstractmethod`
   - Property: `@property` decorator

3. **Advanced Python:**
   - Generator & Yield
   - Decorators
   - Context Manager (`with` statement)
   - Metaclass

4. **Test code:**
   - Pytest: Viết unit test cho từng class
   - Mock: Giả lập yfinance để test

---

**Tài liệu này tóm tắt toàn bộ kiến thức OOP & Python có thể học từ dự án Financial RAG API!** 🎓
"# python_ai_core" 
