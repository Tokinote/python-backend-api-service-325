import os


class Settings:
    PROJECT_NAME: str = os.getenv("PROJECT_NAME", "python-backend-api-service-325")
    VERSION: str = "0.1.0"
    API_V1_STR: str = "/api/v1"


settings = Settings()
