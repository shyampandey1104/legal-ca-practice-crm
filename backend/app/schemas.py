from typing import Optional
from pydantic import BaseModel, ConfigDict

class ClientBase(BaseModel):
    client_code: str
    entity_name: str
    gstin: str
    partner: str
    status: str

class ClientCreate(ClientBase):
    pass

class ClientOut(ClientBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ComplianceFilingBase(BaseModel):
    filing_type: str
    client_name: str
    due_date: str
    assignee: str
    status: str

class ComplianceFilingCreate(ComplianceFilingBase):
    pass

class ComplianceFilingOut(ComplianceFilingBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class CaseDocketBase(BaseModel):
    case_no: str
    client_name: str
    forum: str
    next_hearing: str
    status: str

class CaseDocketCreate(CaseDocketBase):
    pass

class CaseDocketOut(CaseDocketBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class RetainerInvoiceBase(BaseModel):
    invoice_no: str
    client_name: str
    service_scope: str
    amount: float
    status: str

class RetainerInvoiceCreate(RetainerInvoiceBase):
    pass

class RetainerInvoiceOut(RetainerInvoiceBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

