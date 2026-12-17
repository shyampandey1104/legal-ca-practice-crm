    export const APP_META = {
  "title": "LexTax Legal, CA & Tax Consultancy Practice CRM",
  "subtitle": "Full-Stack Practice Management CRM \u2014 Clients (PAN/GSTIN), Compliance Deadlines, Case Dockets & Retainers",
  "brand": "LexTax",
  "accent": "slate",
  "accentHex": "#334155",
  "stack": "React 18 \u2022 FastAPI \u2022 SQLAlchemy"
};

    export const KPI_CARDS = [
  {
    "label": "Active Corporate Clients",
    "value": "248",
    "delta": "+14"
  },
  {
    "label": "Filings Due This Week",
    "value": "37",
    "delta": "GSTR-3B / TDS"
  },
  {
    "label": "Active Court / ITAT Cases",
    "value": "29",
    "delta": "+3"
  },
  {
    "label": "Monthly Retainer Billing",
    "value": "\u20b926.8L",
    "delta": "+11.2%"
  }
];

    export const REVENUE_SERIES = [
  {
    "month": "Jul",
    "value": 21
  },
  {
    "month": "Aug",
    "value": 22.4
  },
  {
    "month": "Sep",
    "value": 24.8
  },
  {
    "month": "Oct",
    "value": 25.1
  },
  {
    "month": "Nov",
    "value": 25.9
  },
  {
    "month": "Dec",
    "value": 26.8
  }
];

    export const MODULES = [
  {
    "key": "clients",
    "label": "Client Master (PAN/GSTIN)",
    "singular": "Client",
    "endpoint": "/api/clients",
    "fields": [
      {
        "name": "client_code",
        "label": "Client ID",
        "type": "text",
        "primary": true
      },
      {
        "name": "entity_name",
        "label": "Client / Company",
        "type": "text",
        "primary": true
      },
      {
        "name": "gstin",
        "label": "GSTIN / PAN",
        "type": "text"
      },
      {
        "name": "partner",
        "label": "Engagement Partner",
        "type": "text"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Active",
          "Pending",
          "Overdue"
        ],
        "default": "Active"
      }
    ],
    "seed": [
      {
        "id": 1,
        "client_code": "CL-901",
        "entity_name": "Finest Coating Pvt Ltd",
        "gstin": "27AABCF4129K1Z4",
        "partner": "CA Shyam Pandey",
        "status": "Active"
      },
      {
        "id": 2,
        "client_code": "CL-902",
        "entity_name": "Samwadini Tech LLP",
        "gstin": "27AADCS8821M1Z8",
        "partner": "Adv. R. Deshmukh",
        "status": "Active"
      },
      {
        "id": 3,
        "client_code": "CL-903",
        "entity_name": "Panorama Developers",
        "gstin": "27AABCP9910R1Z1",
        "partner": "CA Meera Iyer",
        "status": "Active"
      }
    ]
  },
  {
    "key": "compliance",
    "label": "GST / ITR / ROC Calendar",
    "singular": "Compliance Filing",
    "endpoint": "/api/compliance",
    "fields": [
      {
        "name": "filing_type",
        "label": "Return / Form",
        "type": "select",
        "options": [
          "GSTR-3B",
          "GSTR-1",
          "TDS 26Q",
          "ROC AOC-4",
          "ITR-6 Audit"
        ],
        "default": "GSTR-3B"
      },
      {
        "name": "client_name",
        "label": "Client",
        "type": "text",
        "primary": true
      },
      {
        "name": "due_date",
        "label": "Statutory Due Date",
        "type": "date"
      },
      {
        "name": "assignee",
        "label": "Assigned Staff",
        "type": "text"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Pending",
          "In Progress",
          "Completed",
          "Overdue"
        ],
        "default": "In Progress"
      }
    ],
    "seed": [
      {
        "id": 1,
        "filing_type": "GSTR-3B",
        "client_name": "Finest Coating Pvt Ltd",
        "due_date": "2026-12-20",
        "assignee": "Rohan (Article)",
        "status": "In Progress"
      },
      {
        "id": 2,
        "filing_type": "ROC AOC-4",
        "client_name": "Samwadini Tech LLP",
        "due_date": "2026-12-25",
        "assignee": "Priya (CS)",
        "status": "Pending"
      },
      {
        "id": 3,
        "filing_type": "TDS 26Q",
        "client_name": "Panorama Developers",
        "due_date": "2026-12-15",
        "assignee": "Ankit (CA)",
        "status": "Completed"
      }
    ]
  },
  {
    "key": "cases",
    "label": "Legal & Tax Case Dockets",
    "singular": "Case Docket",
    "endpoint": "/api/cases",
    "fields": [
      {
        "name": "case_no",
        "label": "Case / Appeal #",
        "type": "text",
        "primary": true
      },
      {
        "name": "client_name",
        "label": "Client",
        "type": "text",
        "primary": true
      },
      {
        "name": "forum",
        "label": "Court / Tribunal",
        "type": "select",
        "options": [
          "ITAT Mumbai",
          "Bombay High Court",
          "NCLT",
          "GST Appellate Authority"
        ],
        "default": "ITAT Mumbai"
      },
      {
        "name": "next_hearing",
        "label": "Next Hearing",
        "type": "date"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Scheduled",
          "In Progress",
          "Completed"
        ],
        "default": "Scheduled"
      }
    ],
    "seed": [
      {
        "id": 1,
        "case_no": "ITA-4412/MUM/2026",
        "client_name": "Panorama Developers",
        "forum": "ITAT Mumbai",
        "next_hearing": "2026-12-23",
        "status": "Scheduled"
      },
      {
        "id": 2,
        "case_no": "GSTA-119/2026",
        "client_name": "Finest Coating Pvt Ltd",
        "forum": "GST Appellate Authority",
        "next_hearing": "2026-12-29",
        "status": "In Progress"
      }
    ]
  },
  {
    "key": "retainers",
    "label": "Retainer & Fee Invoices",
    "singular": "Retainer Invoice",
    "endpoint": "/api/retainers",
    "fields": [
      {
        "name": "invoice_no",
        "label": "Invoice #",
        "type": "text",
        "primary": true
      },
      {
        "name": "client_name",
        "label": "Client",
        "type": "text",
        "primary": true
      },
      {
        "name": "service_scope",
        "label": "Scope",
        "type": "text"
      },
      {
        "name": "amount",
        "label": "Fee (INR)",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Paid",
          "Pending",
          "Overdue"
        ],
        "default": "Pending"
      }
    ],
    "seed": [
      {
        "id": 1,
        "invoice_no": "LT-2026-601",
        "client_name": "Finest Coating Pvt Ltd",
        "service_scope": "Monthly GST + Statutory Audit",
        "amount": 65000,
        "status": "Paid"
      },
      {
        "id": 2,
        "invoice_no": "LT-2026-602",
        "client_name": "Panorama Developers",
        "service_scope": "ITAT Representation Retainer",
        "amount": 125000,
        "status": "Pending"
      }
    ]
  }
];
