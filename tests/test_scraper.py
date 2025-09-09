import unittest
from main import get_latest_news


class TestNewsScraper(unittest.TestCase):
    def test_get_latest_news_valid_url(self):
        # Đây là URL của bạn
        url = "https://tuoitre.vn"  # Ví dụ
        news = get_latest_news(url)
        self.assertIsNotNone(news)
        self.assertIsInstance(news, list)
        self.assertTrue(len(news) > 0)
        print("\nKiểm tra thành công: Hàm lấy tin tức hoạt động đúng!")

    def test_get_latest_news_invalid_url(self):
        url = "https://invalid-url-for-test.com"
        news = get_latest_news(url)
        self.assertIsInstance(news, list)
        self.assertEqual(len(news), 0)
        print("\nKiểm tra thành công: Xử lý URL không hợp lệ!")


if __name__ == '__main__':
    unittest.main()