from __future__ import annotations
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from urllib.parse import quote_plus
from tigerx_rebalance.core.config import settings

def build_connection_string() -> str:
    # mssql+pyodbc://USER:PASSWORD@SERVER/DB?driver=ODBC+Driver+18+for+SQL+Server&TrustServerCertificate=yes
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
    conn_str = build_connection_string()
    return create_engine(conn_str, pool_pre_ping=True, fast_executemany=True)

def ping() -> bool:
    try:
        with engine().connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception as e:
        # You can log here if needed
        return False
