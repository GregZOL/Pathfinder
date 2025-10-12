"""Centralized configuration using environment variables.

Defines simple runtime settings for database, JWT, and behavior flags.
"""
from pydantic import BaseSettings


class Settings(BaseSettings):
    # Environment name (for health/debug)
    env_name: str = "dev"

    # Security / JWT
    secret_key: str = "DEV_ONLY_CHANGE_ME"
    jwt_exp_hours: int = 12

    # Fake paywall beta code
    beta_code: str = "PF-BETA-2025"

    # Database (MySQL optional)
    mysql_dsn: str | None = None

    class Config:
        case_sensitive = False
        env_file = None
        fields = {
            "secret_key": {"env": ["SECRET_KEY"]},
            "jwt_exp_hours": {"env": ["JWT_EXP_HOURS"]},
            "beta_code": {"env": ["BETA_CODE"]},
            "mysql_dsn": {"env": ["MYSQL_DSN"]},
            "env_name": {"env": ["ENV", "ENV_NAME"]},
        }


settings = Settings()

