"""Application configuration and domain constants."""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration shared across environments."""

    APP_NAME = "Arya Kansara | AI Engineer Portfolio"
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-portfolio-secret-key")
    RESUME_STATIC_SUBPATH = "resume/Arya_Kansara_Resume.pdf"


class DevelopmentConfig(Config):
    """Local development configuration."""

    DEBUG = True


class TestingConfig(Config):
    """Automated testing configuration."""

    TESTING = True
    DEBUG = False


class ProductionConfig(Config):
    """Production deployment configuration."""

    DEBUG = False


CONFIG_MAP = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def get_config(env_name: str | None = None) -> type[Config]:
    """Return configuration class for the requested environment."""
    if env_name:
        resolved = env_name.lower()
    elif os.getenv("FLASK_ENV"):
        resolved = os.getenv("FLASK_ENV", "development").lower()
    elif os.getenv("VERCEL") == "1" or os.getenv("VERCEL_ENV") in {"production", "preview"}:
        resolved = "production"
    else:
        resolved = "development"
    return CONFIG_MAP.get(resolved, DevelopmentConfig)
