from pydantic_settings import BaseSettings



class Settings(BaseSettings):
    # Application
    APP_NAME: str = "FastAPI Web Admin"
    APP_DEBUG: bool = True
    APP_URL: str = "http://localhost:8000"
    
    database_url: str = "sqlite:///.shop.db"
 
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]

    static_dir: str = "static"
    
    image_dir:str = "static/image"
    

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

