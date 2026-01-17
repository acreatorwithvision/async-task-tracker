from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str="async-task-tracker"
    env: str = "local"
    debug: bool=False


    model_config=SettingsConfigDict(
            env_file=".env",
            env_file_encoding="utf-8",
            case_insensitive=False)

Settings=Settings()
