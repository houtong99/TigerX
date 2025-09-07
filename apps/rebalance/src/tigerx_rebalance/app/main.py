from fastapi import FastAPI
from pydantic import BaseModel
from loguru import logger

app = FastAPI(title="TigerX Rebalance (TXR)", version="1.0.0") # change

class PlanRequest(BaseModel):
    as_of_date: str
    skus: list[str] | None = None
    dry_run: bool = True

class DispatchRequest(BaseModel):
    plan_id: str
    approve: bool = True
    comment: str | None = None

@app.get("/txr/api/v1/health")
def health():
    return {"ok": True, "service": "tigerx-rebalance"}

@app.post("/txr/api/v1/plans/generate")
def generate_plan(req: PlanRequest):
    logger.info(f"Generate plan as_of={req.as_of_date}, dry_run={req.dry_run}, skus={req.skus}")
    # TODO: bridge -> logic -> optimize -> persist
    return {"plan_id": "TXR-2025-0001", "status": "pending_approval"}

@app.post("/txr/api/v1/orders/dispatch")
def dispatch_order(req: DispatchRequest):
    logger.info(f"Dispatch plan={req.plan_id}, approve={req.approve}, comment={req.comment}")
    # TODO: approval + ERP dispatch + audit
    return {"plan_id": req.plan_id, "status": "dispatched" if req.approve else "rejected"}
