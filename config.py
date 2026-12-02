import os


def _database_url():
    database_url = (
        os.environ.get("DATABASE_URL")
        or os.environ.get("POSTGRES_URL")
    )
    if database_url and database_url.startswith("postgres://"):
        return "postgresql+psycopg://" + database_url[len("postgres://"):]
    if database_url and database_url.startswith("postgresql://"):
        return "postgresql+psycopg://" + database_url[len("postgresql://"):]
    return database_url


class Config:
    APP_ENV = os.environ.get("APP_ENV", "development").strip().lower()

    SECRET_KEY = os.environ.get("SECRET_KEY")
    if not SECRET_KEY:
        if APP_ENV == "production":
            raise RuntimeError("SECRET_KEY must be configured in production.")
        SECRET_KEY = "local-development-only-change-before-deploying"

    SQLALCHEMY_DATABASE_URI = _database_url()
    if not SQLALCHEMY_DATABASE_URI:
        if APP_ENV == "production":
            raise RuntimeError("DATABASE_URL must be configured in production.")
        SQLALCHEMY_DATABASE_URI = "sqlite:///school.db"

    APP_BASE_URL = os.environ.get("APP_BASE_URL", "").strip().rstrip("/")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SESSION_COOKIE_SECURE = APP_ENV == "production"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
