from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    CAMPUS_LATITUDE: float
    CAMPUS_LONGITUDE: float
    CAMPUS_RADIUS_METERS: int = 100
    FIREBASE_CREDENTIALS_PATH: str = ""

    class Config:
        env_file = ".env"

settings = Settings()
