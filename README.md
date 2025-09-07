# TigerX Monorepo

This monorepo hosts next‑gen Tiger platform modules:

- **apps/rebalance** (TXR): Inventory Rebalancing API (FastAPI / Python)
- **apps/reports-service** (TXR-Reports): Reporting helpers (APIs feeding Power BI / exports)
- **apps/console** (TX Console): lightweight admin/approval UI (FastAPI templating placeholder)
- **apps/bridge** (TX Bridge): scheduled jobs to fetch/land data between SQL Server and Power BI
- **libs/core**: shared config/logging/types
- **libs/io**: connectors for SQL / Power BI
- **libs/optim**: optimization helpers (MILP/heuristics)
- **infra**: DB schema, seeds, IaC stubs

## Quickstart (dev)
```bash
# Create a shared dev env for the whole monorepo
conda env create -f environment-dev.yml
conda activate tigerx-dev

# Run Rebalance API
uvicorn tigerx_rebalance.app.main:app --reload --port 8000
# http://127.0.0.1:8000/txr/api/v1/health
```

## Structure and philosophy
Start as a **modular monolith** with clear boundaries. Each app can later be split out as a service.
