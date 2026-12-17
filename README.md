    # LexTax Legal, CA & Tax Consultancy Practice CRM

    > Full-Stack Practice Management CRM — Clients (PAN/GSTIN), Compliance Deadlines, Case Dockets & Retainers

    ![Stack](https://img.shields.io/badge/Stack-React%20%2B%20FastAPI%20%2B%20SQLite-0f172a?style=flat-square)
    ![Frontend](https://img.shields.io/badge/Frontend-React%2018%20%2B%20Tailwind%20CSS-2563eb?style=flat-square)
    ![License](https://img.shields.io/badge/License-MIT-10b981?style=flat-square)

    ## Architecture Overview

    ```mermaid
    flowchart LR
        UI["React 18 + Vite + Tailwind Dashboard"] -->|REST JSON| API["FastAPI + SQLAlchemy Backend"]
        API --> DB["Persistent Database / Seed Engine"]
        API --> DOCKER[Docker Compose Deployment]
    ```

    ## Core Modules Included

    - **Client Master (PAN/GSTIN)** (`/api/clients`): Manage Client records with real-time search, creation modal, status workflows, and deletion.
- **GST / ITR / ROC Calendar** (`/api/compliance`): Manage Compliance Filing records with real-time search, creation modal, status workflows, and deletion.
- **Legal & Tax Case Dockets** (`/api/cases`): Manage Case Docket records with real-time search, creation modal, status workflows, and deletion.
- **Retainer & Fee Invoices** (`/api/retainers`): Manage Retainer Invoice records with real-time search, creation modal, status workflows, and deletion.

    ## REST API Reference

    | Methods | Endpoint | Description |
    | --- | --- | --- |
    | `GET` | `/health` | Service health check |
    | `GET` | `/api/dashboard` | Real-time KPI & record count summary |
    | `GET / POST / DELETE` | `/api/clients` | Full CRUD for Client Master (PAN/GSTIN) |
| `GET / POST / DELETE` | `/api/compliance` | Full CRUD for GST / ITR / ROC Calendar |
| `GET / POST / DELETE` | `/api/cases` | Full CRUD for Legal & Tax Case Dockets |
| `GET / POST / DELETE` | `/api/retainers` | Full CRUD for Retainer & Fee Invoices |

    ## Quick Start

    ### 1. Run Backend API
    ```bash
    cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8010
    ```

    ### 2. Run React Frontend
    ```bash
    cd frontend
    npm install
    npm run dev
    ```

    ### 3. Run with Docker Compose
    ```bash
    docker compose up --build
    ```

    ## Project Structure

    ```text
    legal-ca-practice-crm/
    ├── backend/          # FastAPI + SQLAlchemy REST API, models, seed data & tests
    ├── frontend/         # React 18 + Vite + Tailwind CSS + Recharts Dashboard

    ├── docker-compose.yml
    └── README.md
    ```

    ## Author

    Built by **Shyamkumar Pandey** ([@shyampandey1104](https://github.com/shyampandey1104)).
