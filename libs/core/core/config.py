from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    sql_server: str = Field("localhost", env="SQL_SERVER")
    sql_db: str = Field("Tiger", env="SQL_DB")
    sql_user: str | None = Field(None, env="SQL_USER")
    sql_password: str | None = Field(None, env="SQL_PASSWORD")
    sql_odbc_driver: str = Field("ODBC Driver 18 for SQL Server", env="SQL_ODBC_DRIVER")
    sql_trust_cert: bool = Field(True, env="SQL_TRUST_CERT")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
