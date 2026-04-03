import streamlit as st
import requests

st.set_page_config(page_title="Pi Financial AI", layout="wide")
st.title("🤖 Pi Associates - Financial RAG Assistant")

# Sidebar để nhập mã cổ phiếu
with st.sidebar:
    st.header("Cấu hình dữ liệu")
    ticker = st.text_input("Nhập mã cổ phiếu (Ticker):", value="AAPL").upper()
    if st.button("Cào dữ liệu & Vector hóa"):
        with st.spinner(f"Đang xử lý dữ liệu cho {ticker}..."):
            res = requests.post(f"http://localhost:8000/api/ingest/{ticker}")
            if res.status_code == 200:
                st.success(res.json()['message'])
            else:
                st.error("Lỗi khi cào dữ liệu.")

# Khung Chat chính
st.subheader(f"Hỏi đáp về mã {ticker}")
query = st.text_input("Nhập câu hỏi của bạn:")

if st.button("Hỏi AI"):
    if query:
        with st.spinner("Gemini đang suy nghĩ..."):
            res = requests.post("http://localhost:8000/api/rag/ask", json={"query": query, "ticker": ticker})
            if res.status_code == 200:
                data = res.json()
                st.write("**Trả lời:**", data['answer'])
                with st.expander("Nguồn tham khảo"):
                    for src in data['sources']:
                        st.write(f"- {src}")
            else:
                st.error("Lỗi gọi API.")