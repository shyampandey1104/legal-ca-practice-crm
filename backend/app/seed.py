from sqlalchemy.orm import Session
from app import models

def seed_initial_data(db: Session):
    if db.query(models.Client).count() == 0:
        for row in [{'client_code': 'CL-901', 'entity_name': 'Finest Coating Pvt Ltd', 'gstin': '27AABCF4129K1Z4', 'partner': 'CA Shyam Pandey', 'status': 'Active'}, {'client_code': 'CL-902', 'entity_name': 'Samwadini Tech LLP', 'gstin': '27AADCS8821M1Z8', 'partner': 'Adv. R. Deshmukh', 'status': 'Active'}, {'client_code': 'CL-903', 'entity_name': 'Panorama Developers', 'gstin': '27AABCP9910R1Z1', 'partner': 'CA Meera Iyer', 'status': 'Active'}]:
            db.add(models.Client(**row))
    if db.query(models.ComplianceFiling).count() == 0:
        for row in [{'filing_type': 'GSTR-3B', 'client_name': 'Finest Coating Pvt Ltd', 'due_date': '2026-12-20', 'assignee': 'Rohan (Article)', 'status': 'In Progress'}, {'filing_type': 'ROC AOC-4', 'client_name': 'Samwadini Tech LLP', 'due_date': '2026-12-25', 'assignee': 'Priya (CS)', 'status': 'Pending'}, {'filing_type': 'TDS 26Q', 'client_name': 'Panorama Developers', 'due_date': '2026-12-15', 'assignee': 'Ankit (CA)', 'status': 'Completed'}]:
            db.add(models.ComplianceFiling(**row))
    if db.query(models.CaseDocket).count() == 0:
        for row in [{'case_no': 'ITA-4412/MUM/2026', 'client_name': 'Panorama Developers', 'forum': 'ITAT Mumbai', 'next_hearing': '2026-12-23', 'status': 'Scheduled'}, {'case_no': 'GSTA-119/2026', 'client_name': 'Finest Coating Pvt Ltd', 'forum': 'GST Appellate Authority', 'next_hearing': '2026-12-29', 'status': 'In Progress'}]:
            db.add(models.CaseDocket(**row))
    if db.query(models.RetainerInvoice).count() == 0:
        for row in [{'invoice_no': 'LT-2026-601', 'client_name': 'Finest Coating Pvt Ltd', 'service_scope': 'Monthly GST + Statutory Audit', 'amount': 65000, 'status': 'Paid'}, {'invoice_no': 'LT-2026-602', 'client_name': 'Panorama Developers', 'service_scope': 'ITAT Representation Retainer', 'amount': 125000, 'status': 'Pending'}]:
            db.add(models.RetainerInvoice(**row))
    db.commit()
