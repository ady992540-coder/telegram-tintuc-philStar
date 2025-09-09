# main.py
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Import các biến cấu hình và hàm lấy tin tức
from config import TELEGRAM_BOT_TOKEN, NEWS_WEBSITE_URL
from scraper import get_latest_news

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_name = update.effective_user.first_name
    await update.message.reply_text(
        f'Chào {user_name}! 👋 Bot tin tức đã sẵn sàng.\n'
        f'Gõ lệnh /news để nhận tin tức mới nhất.'
    )


async def send_latest_news(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    news = get_latest_news(NEWS_WEBSITE_URL)
    if news:
        message = "📰 **Tin tức mới nhất:**\n\n" + "\n".join(news)
        await update.message.reply_markdown_v2(
            message.replace('.', r'\.').replace('-', r'\-').replace('(', r'\(').replace(')', r'\)').replace('_',
                                                                                                            r'\_').replace(
                '*', r'\*')
        )
    else:
        await update.message.reply_text("Không thể lấy tin tức vào lúc này. Vui lòng thử lại sau.")


def main() -> None:
    if not TELEGRAM_BOT_TOKEN:
        logger.error("Không tìm thấy TELEGRAM_BOT_TOKEN. Vui lòng kiểm tra file .env.")
        return

    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("news", send_latest_news))

    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()