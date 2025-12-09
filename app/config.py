from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    mongodb_uri: str
    database_name: str = "blog_db"

    model_config = {
        "env_file": ".env",
        "extra": "ignore"
    }


settings = Settings()
