from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

_base_config = SettingsConfigDict (
    env_file = ".env",
    extra = "ignore",
)

class DatabaseSettings(BaseSettings):
    """Database configuration settings"""
    
    POSTGRES_SERVER: str = Field(default="localhost", description="PostgreSQL server host")
    POSTGRES_PORT: int = Field(default=5432, description="PostgreSQL server port")
    POSTGRES_USER: str = Field(description="PostgreSQL username")
    POSTGRES_PASSWORD: str = Field(description="PostgreSQL password")
    POSTGRES_DB: str = Field(description="PostgreSQL database name")
    
    @property
    def POSTGRES_URL(self) -> str:
        """Generate the database URL for SQLAlchemy"""
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
    
    model_config = _base_config

class SecuritySettings(BaseSettings):
    JWT_SECRET_KEY: str = Field(description="Secret key for JWT encoding and decoding")
    JWT_ALGORITHM: str = Field(default="HS256", description="Algorithm used for JWT")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30, description="Access token expiration time in minutes")

    model_config = _base_config

# Create a global instance
database_settings = DatabaseSettings()
security_settings = SecuritySettings()
