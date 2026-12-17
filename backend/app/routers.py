from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix='/api', tags=['ERP Modules'])

@router.get('/clients', response_model=List[schemas.ClientOut])
def list_clients(db: Session = Depends(get_db)):
    return db.query(models.Client).order_by(models.Client.id.desc()).all()

@router.post('/clients', response_model=schemas.ClientOut, status_code=201)
def create_clients(payload: schemas.ClientCreate, db: Session = Depends(get_db)):
    item = models.Client(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/clients/{item_id}', status_code=204)
def delete_clients(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Client).filter(models.Client.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Client not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/compliance', response_model=List[schemas.ComplianceFilingOut])
def list_compliance(db: Session = Depends(get_db)):
    return db.query(models.ComplianceFiling).order_by(models.ComplianceFiling.id.desc()).all()

@router.post('/compliance', response_model=schemas.ComplianceFilingOut, status_code=201)
def create_compliance(payload: schemas.ComplianceFilingCreate, db: Session = Depends(get_db)):
    item = models.ComplianceFiling(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/compliance/{item_id}', status_code=204)
def delete_compliance(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.ComplianceFiling).filter(models.ComplianceFiling.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Compliance Filing not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/cases', response_model=List[schemas.CaseDocketOut])
def list_cases(db: Session = Depends(get_db)):
    return db.query(models.CaseDocket).order_by(models.CaseDocket.id.desc()).all()

@router.post('/cases', response_model=schemas.CaseDocketOut, status_code=201)
def create_cases(payload: schemas.CaseDocketCreate, db: Session = Depends(get_db)):
    item = models.CaseDocket(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/cases/{item_id}', status_code=204)
def delete_cases(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.CaseDocket).filter(models.CaseDocket.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Case Docket not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/retainers', response_model=List[schemas.RetainerInvoiceOut])
def list_retainers(db: Session = Depends(get_db)):
    return db.query(models.RetainerInvoice).order_by(models.RetainerInvoice.id.desc()).all()

@router.post('/retainers', response_model=schemas.RetainerInvoiceOut, status_code=201)
def create_retainers(payload: schemas.RetainerInvoiceCreate, db: Session = Depends(get_db)):
    item = models.RetainerInvoice(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/retainers/{item_id}', status_code=204)
def delete_retainers(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.RetainerInvoice).filter(models.RetainerInvoice.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Retainer Invoice not found')
    db.delete(item)
    db.commit()
    return None

