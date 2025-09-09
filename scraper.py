# scraper.py
import requests
from bs4 import BeautifulSoup
import logging

logger = logging.getLogger(__name__)


def get_latest_news(url):
    """
    Hàm này lấy tin tức mới nhất từ một URL.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')

        news_elements = []

        # 1. Lấy tin nổi bật từ thẻ div có class 'title'
        headline_divs = soup.find_all('div', class_='title')
        for element in headline_divs:
            link_tag = element.find('a')
            if link_tag and link_tag.get('href'):
                news_elements.append(link_tag)

        # 2. Lấy các tin khác từ thẻ h2 có class 'article__title'
        article_titles = soup.find_all('h2', class_='article__title')
        for element in article_titles:
            link_tag = element.find('a')
            if link_tag and link_tag.get('href'):
                news_elements.append(link_tag)

        news_list = []
        # Chỉ lấy 5 tin mới nhất để tránh quá tải
        for link_tag in news_elements[:5]:
            title = link_tag.get_text(strip=True)
            link = link_tag.get('href')
            news_list.append(f"**{title}**\nĐọc thêm: {link}\n")

        return news_list

    except requests.RequestException as e:
        logger.error(f"Lỗi khi lấy tin tức: {e}")
        return []