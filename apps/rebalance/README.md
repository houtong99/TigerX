# TigerX Rebalance (TXR)

AI-driven store inventory rebalancing engine bridging Power BI (article) and SQL Server (SKU).
Tech: Python + FastAPI + PuLP/OR-Tools.

## Quickstart
```bash
conda env create -f environment.yml
conda activate tigerx
uvicorn tigerx_rebalance.app.main:app --reload --port 8000
# http://127.0.0.1:8000/txr/api/v1/health
```

## Project layout
- `src/tigerx_rebalance/app` FastAPI API & minimal console
- `bridge` connectors for SQL Server & Power BI
- `logic` rules & features
- `optimize` MILP/heuristics
- `dispatch` ERP/Tiger integration
- `monitor` execution & KPIs
- `infra` schema & seeds
```

## SQL Server connector (first ping)
1) Copy `.env.example` to `.env` and fill `SQL_*`.
2) In VS Code, run **Task: Pytest** — `test_sql_ping` will ping the DB when env is set.

Env variables:
- `SQL_SERVER` (e.g. `server.company.local,1433` or `tcp:servername,1433`)
- `SQL_DB`
- `SQL_USER` / `SQL_PASSWORD` (omit both to use trusted/SSO if available)
- `SQL_ODBC_DRIVER` (default: `ODBC Driver 18 for SQL Server`)
- `SQL_TRUST_CERT` (`true` to allow self-signed during dev)
