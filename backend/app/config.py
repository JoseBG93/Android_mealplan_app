import os
import timedelta


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY')
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY')
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(minutes=int(os.environ.get("JWT_ACCESS_TOKEN_EXPIRES_MINUTES", "30")))
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=int(os.environ.get("JWT_REFRESH_TOKEN_EXPIRES_DAYS", "7")))
    DATABASE_PATH = os.environ.get('DATABASE_PATH')
    DATABASE_ENCRYPTION_KEY = os.environ.get('DATABASE_ENCRYPTION_KEY')
    RATELIMIT_DEFAULT = os.environ.get('RATELIMIT_DEFAULT')
    RATELIMIT_LOGIN = os.environ.get('RATELIMIT_LOGIN')
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS')
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.environ.get("DATABASE_PATH", "instance/mealplan.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    LOG_LEVEL = os.environ.get('LOG_LEVEL')
    LOG_FILE = os.environ.get('LOG_FILE')
    config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}