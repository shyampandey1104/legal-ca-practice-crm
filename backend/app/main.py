from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app import models
from app.database import Base, SessionLocal, engine, get_db
from app.routers import router
from app.seed import seed_initial_data


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_initial_data(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="LexTax Legal, CA & Tax Consultancy Practice CRM API",
    description="Full-Stack Practice Management CRM — Clients (PAN/GSTIN), Compliance Deadlines, Case Dockets & Retainers",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "legal-ca-practice-crm"}


@app.get("/api/dashboard")
def dashboard_summary(db: Session = Depends(get_db)):
    return {
        "service": "LexTax Legal, CA & Tax Consultancy Practice CRM",
        "counts": {
            "clients": db.query(models.Client).count(),
        "compliance": db.query(models.ComplianceFiling).count(),
        "cases": db.query(models.CaseDocket).count(),
        "retainers": db.query(models.RetainerInvoice).count()
        },
    }
