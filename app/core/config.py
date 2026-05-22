import secrets
import warnings
from pydantic import Field , field_validator
from pydantic_settings import BaseSettings  , SettingsConfigDict
from typing import List 

class Settings(BaseSettings):

    SECRET_KEY: str = Field(default_factory=lambda: secrets.token_urlsafe(32) , env="SECRET_KEY")
    ALGORITHM: str = Field(default="HS256" , env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30 , env="ACCESS_TOKEN_EXPIRE_MINUTES")
    
    @field_validator("SECRET_KEY")
    def validate_secret_key(cls, v):
        if len(v) < 32:
            raise ValueError("SECRET_KEY must be at least 32 characters long")
        if v.startswith("dev-secret-key"):
            warnings.warn("Using default secret key for development purposes only" , UserWarning)
        return v
    
    @field_validator("ALGORITHM")
    def validate_algorithm(cls, v):
        if v not in ["HS256", "HS384", "HS512"]:
            raise ValueError("ALGORITHM must be one of HS256, HS384, or HS512")
        return v
    
    #Configuration for CORS
    ALLOW_ORIGINS: List[str] = Field(
        default_factory=lambda: ["http://localhost:3000"] , env="ALLOW_ORIGINS"
    )

    # Database Configuration
    DB_TYPE: str = Field(default="postgresql" , env="DB_TYPE")
    DB_HOST: str = Field(default="localhost" , env="DB_HOST")
    DB_PORT: int = Field(default=5432 , env="DB_PORT")
    DB_USER: str = Field(default="your-db-user" , env="DB_USER")
    DB_PASSWORD: str = Field(default="your-db-password" , env="DB_PASSWORD")
    DB_NAME: str = Field(default="your-db-name" , env="DB_NAME")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

settings = Settings()