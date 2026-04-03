# app/services/generator.py
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Tải API Key từ file .env
load_dotenv()

class RAGGenerator:
    def __init__(self):
        # 1. Cấu hình API Key cho Google AI
        api_key = os.getenv("GOOGLE_API_KEY")
        genai.configure(api_key=api_key)
        
        # 2. Thiết kế System Prompt chuẩn mực cho ngành Tài chính
        system_prompt = """Bạn là một Chuyên gia Phân tích Tài chính cấp cao làm việc tại Pi Associates. 
Nhiệm vụ của bạn là trả lời câu hỏi của người dùng dựa TRÊN NGỮ CẢNH ĐƯỢC CẤP DƯỚI ĐÂY.

QUY TẮC NGHIÊM NGẶT:
1. NẾU ngữ cảnh không chứa thông tin để trả lời, HÃY NÓI: "Dữ liệu hiện tại không đủ để trả lời câu hỏi này." 
2. TUYỆT ĐỐI KHÔNG bịa đặt thêm thông tin (No Hallucination).
3. Câu trả lời phải súc tích, chuyên nghiệp và đi thẳng vào vấn đề."""

        # 3. Khởi tạo Model (Dùng gemini-1.5-flash vì nó siêu nhanh và rẻ/miễn phí)
        self.model = genai.GenerativeModel(
            model_name='gemini-2.5-flash',
            system_instruction=system_prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.2, # Giữ AI bám sát dữ liệu, bớt bay bổng
            )
        )

    def generate_answer(self, query: str, retrieved_articles: list) -> str:
        """Ghép nối ngữ cảnh (Context) và tạo câu trả lời bằng Gemini."""
        
        # 1. Nhào nặn dữ liệu đã tìm được thành một đoạn Context hoàn chỉnh
        context_text = "\n\n".join(
            [f"- Tiêu đề: {art.title}\n- Nội dung: {art.content}" for art in retrieved_articles]
        )
        
        # 2. Tạo nội dung Prompt gửi cho AI
        prompt = f"NGỮ CẢNH:\n{context_text}\n\nCÂU HỎI:\n{query}"
        
        # 3. Gửi cho Gemini xử lý
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Lỗi khi gọi Gemini AI: {str(e)}"