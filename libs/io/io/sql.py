from __future__ import annotations
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from urllib.parse import quote_plus
from core.config import settings  # assumes libs are on PYTHONPATH

def build_connection_string() -> str:
    user = settings.sql_user or ""
    pwd = settings.sql_password or ""
    auth = ""
    if user and pwd:
        auth = f"{quote_plus(user)}:{quote_plus(pwd)}@"
    server = settings.sql_server
    db = settings.sql_db
    driver = settings.sql_odbc_driver.replace(' ', '+')
    trust = "yes" if settings.sql_trust_cert else "no"
    return f"mssql+pyodbc://{auth}{server}/{db}?driver={driver}&TrustServerCertificate={trust}"

def engine() -> Engine:
    return create_engine(build_connection_string(), pool_pre_ping=True, fast_executemany=True)

def ping() -> bool:
    try:
        with engine().connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception:
        return False
