import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    bot_token: str
    virustotal_api_key: str
    safe_browsing_api_key: str
    download_dir: str = "downloads"
    log_level: str = "INFO"


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN")
    vt_key = os.getenv("VIRUSTOTAL_API_KEY", "")
    gsb_key = os.getenv("SAFE_BROWSING_API_KEY", "")

    if not token:
        raise ValueError("BOT_TOKEN muhit o'zgaruvchisi topilmadi")

    return Config(
        bot_token=token,
        virustotal_api_key=vt_key,
        safe_browsing_api_key=gsb_key,
    )
