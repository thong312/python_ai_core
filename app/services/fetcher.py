import yfinance as yf
from app.models.news import NewsArticle
from datetime import datetime

class FinanceDataFetcher:
    """Class phụ trách việc kéo dữ liệu từ Yahoo Finance."""
    
    def __init__(self):
        self.max_articles = 5

    def get_news(self, ticker: str) -> list[NewsArticle]:
        try:
            print(f"Đang kéo tin tức cho mã: {ticker}...")
            stock = yf.Ticker(ticker)
            raw_news = stock.news
            
            articles = []
            for item in raw_news[:self.max_articles]:
                # 1. Bóc cái vỏ hộp 'content' ra để lấy dữ liệu bên trong
                news_content = item.get('content', {})
                
                # 2. Lấy tiêu đề và tóm tắt
                title = news_content.get('title', 'Không có tiêu đề')
                summary = news_content.get('summary', '') or news_content.get('description', '')
                
                # 3. Xử lý thời gian (Đổi từ chuỗi '2026-03-31T21:33:46Z' sang datetime)
                pub_date_str = news_content.get('pubDate', '')
                try:
                    pub_date = datetime.strptime(pub_date_str, "%Y-%m-%dT%H:%M:%SZ")
                except ValueError:
                    pub_date = datetime.now() # Backup nếu lỗi format
                
                # 4. Đóng gói vào Pydantic Model
                article = NewsArticle(
                    ticker=ticker.upper(),
                    title=title,
                    content=summary or title, # Tránh trường hợp content bị rỗng
                    published_date=pub_date
                )
                articles.append(article)
                
            return articles
            
        except Exception as e:
            print(f"Lỗi khi lấy tin tức mã {ticker}: {e}")
            return []