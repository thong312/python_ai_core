import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from app.models.news import NewsArticle
import pickle 
import os

class FaissVectorStore:
    def __init__(self):
        print("Đang tải model Embedding (chạy offline, lần đầu sẽ hơi lâu)...")
        # Dùng model siêu nhỏ, siêu nhanh gọn của HuggingFace
        self.model = SentenceTransformer('all-MiniLM-L6-v2') 
        
        # Model này tạo ra vector có độ dài (dimension) là 384
        self.dimension = 384 
        
        # Khởi tạo FAISS index (Chuẩn IndexFlatL2 - so sánh khoảng cách cơ bản nhất)
        self.index = faiss.IndexFlatL2(self.dimension)
        
        # FAISS chỉ lưu vector, không lưu nội dung chữ. 
        # Ta dùng một Dictionary để map (nối) vị trí vector với nội dung bài báo.
        self.metadata_store = {} 
        self.current_id = 0
        
        # Đặt đường dẫn lưu FAISS index và metadata
        self.data_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'data')
        os.makedirs(self.data_dir, exist_ok=True)
        self.index_path = os.path.join(self.data_dir, 'faiss_index.bin')
        self.meta_path = os.path.join(self.data_dir, 'metadata.pkl')

    def add_articles(self, articles: list[NewsArticle]):
        """Nhúng (Embed) danh sách bài báo và đưa vào FAISS"""
        if not articles:
            return 0
            
        # 1. Trích xuất nội dung cần nhúng (ta ghép Title và Content lại cho AI dễ hiểu)
        texts_to_embed = [f"{art.title}. {art.content}" for art in articles]
        
        # 2. Gọi Model biến chữ thành ma trận số học (Vectors)
        embeddings = self.model.encode(texts_to_embed)
        
        # 3. FAISS yêu cầu kiểu dữ liệu numpy float32
        faiss_vectors = np.array(embeddings).astype('float32')
        
        # 4. Thêm vào FAISS và lưu Metadata
        self.index.add(faiss_vectors)
        
        for article in articles:
            self.metadata_store[self.current_id] = article
            self.current_id += 1

        faiss.write_index(self.index, self.index_path)
        with open(self.meta_path, 'wb') as f:
            pickle.dump(self.metadata_store, f)
        print(f"Đã đưa {len(articles)} bài báo vào Vector Store thành công!")

        return len(articles)

    def search(self, query: str, top_k: int = 3) -> list[NewsArticle]:
        """Nhận câu hỏi người dùng, tìm ra top_k bài báo liên quan nhất"""
        if self.index.ntotal == 0:
            return []
            
        # 1. Biến câu hỏi thành Vector
        query_vector = self.model.encode([query]).astype('float32')
        
        # 2. Bấm nút Search của FAISS (trả về khoảng cách và ID của vector giống nhất)
        distances, indices = self.index.search(query_vector, top_k)
        
        # 3. Lấy nội dung bài báo từ metadata_store dựa vào ID
        results = []
        for i in indices[0]: # indices[0] vì ta chỉ truyền vào 1 câu hỏi
            if i != -1 and i in self.metadata_store: # -1 nghĩa là không tìm thấy
                results.append(self.metadata_store[i])
                
        return results