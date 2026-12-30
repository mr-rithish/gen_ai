import os
from pathlib import Path


def _load_env_file():
    env_file = Path(__file__).with_name(".env")
    try:
        lines = env_file.read_text().splitlines()
    except FileNotFoundError:
        return

    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, separator, value = line.partition("=")
        if not separator or not name.strip():
            raise ValueError(f"Invalid entry in {env_file.name}")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        os.environ.setdefault(name.strip(), value)


_load_env_file()


def _required_env(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Required environment variable {name} is not set")
    return value

# API Keys
TELEGRAM_BOT_TOKEN = _required_env("TELEGRAM_BOT_TOKEN")
GEMINI_API_KEY = _required_env("GEMINI_API_KEY")
MAPS_API_EMAIL = os.getenv("MAPS_API_EMAIL", "caregenie-bot@example.com")

# Bot Settings
MAX_MESSAGE_LENGTH = 4000
# Primary/secondary model defaults can be overridden via env vars.
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-2.5-flash")
GEMINI_FALLBACK_MODEL = os.getenv("GEMINI_FALLBACK_MODEL", "models/gemini-2.0-flash-thinking-exp-01-21")
GEMINI_MAX_CALLS_PER_MINUTE = int(os.getenv("GEMINI_MAX_CALLS_PER_MINUTE", "8"))

# Timezone (IANA name, e.g., "Asia/Kolkata", "Europe/Berlin")
BOT_TIMEZONE = os.getenv("BOT_TIMEZONE", "Asia/Kolkata")

MAPS_GEOSERVICE = {
    "radius": int(os.getenv("HOSPITAL_SEARCH_RADIUS", "5000")),  # meters
    "contact_email": MAPS_API_EMAIL,
}
MAPS_MAX_RESULTS = int(os.getenv("HOSPITAL_MAX_RESULTS", "5"))