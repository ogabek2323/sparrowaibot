import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode

from config import load_config
from services.virustotal import VirusTotalService
from services.safe_browsing import SafeBrowsingService
from scanner.url_scanner import URLScanner
from scanner.apk_scanner import APKScanner
from scanner.file_scanner import FileScanner
from bot.handlers import start_router, url_router, apk_router, file_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


async def main() -> None:
    config = load_config()
    os.makedirs(config.download_dir, exist_ok=True)

    vt_service = VirusTotalService(config.virustotal_api_key)
    gsb_service = SafeBrowsingService(config.safe_browsing_api_key)
    url_scanner = URLScanner(vt_service, gsb_service)
    apk_scanner = APKScanner(vt_service)
    file_scanner = FileScanner(vt_service)

    bot = Bot(token=config.bot_token, default_parse_mode=ParseMode.HTML)
    dp = Dispatcher()

    dp.include_router(start_router)
    dp.include_router(url_router)
    dp.include_router(apk_router)
    dp.include_router(file_router)

    dp.workflow_data.update(
        url_scanner=url_scanner,
        apk_scanner=apk_scanner,
        file_scanner=file_scanner,
        download_dir=config.download_dir,
    )

    logger.info("SparrowAI bot ishga tushmoqda...")
    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()
        logger.info("Bot to'xtatildi.")


if __name__ == "__main__":
    asyncio.run(main())
