from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String
from app.database import Base

class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True, index=True)
    client_code = Column(String(255), nullable=False)
    entity_name = Column(String(255), nullable=False)
    gstin = Column(String(255), nullable=False)
    partner = Column(String(255), nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class ComplianceFiling(Base):
    __tablename__ = "compliance"
    id = Column(Integer, primary_key=True, index=True)
    filing_type = Column(String(255), nullable=False)
    client_name = Column(String(255), nullable=False)
    due_date = Column(String(255), nullable=False)
    assignee = Column(String(255), nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class CaseDocket(Base):
    __tablename__ = "cases"
    id = Column(Integer, primary_key=True, index=True)
    case_no = Column(String(255), nullable=False)
    client_name = Column(String(255), nullable=False)
    forum = Column(String(255), nullable=False)
    next_hearing = Column(String(255), nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class RetainerInvoice(Base):
    __tablename__ = "retainers"
    id = Column(Integer, primary_key=True, index=True)
    invoice_no = Column(String(255), nullable=False)
    client_name = Column(String(255), nullable=False)
    service_scope = Column(String(255), nullable=False)
    amount = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

