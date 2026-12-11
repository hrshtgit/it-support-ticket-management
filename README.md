# IT Support Ticket Management System

An IT department requires an application to track employee technical issues and their resolution status.

REST API built with **Python, FastAPI, SQLAlchemy 2.0 and Pydantic v2**, with a modular layered structure, full CRUD, validation and centralized exception handling.

## Project structure

```
app/
├── main.py            # App factory, lifespan (table creation), router + handler registration
├── database.py        # Engine, session factory, get_db dependency
├── models.py          # SQLAlchemy model: SupportTicket
├── schemas.py         # Pydantic Create / Update / Response schemas + enums
├── crud.py            # Data-access functions (business logic)
├── exceptions.py      # Custom exceptions + global handlers
└── routers/
    └── tickets.py    # HTTP endpoints
tests/
└── test_api.py        # pytest suite (in-memory SQLite)
```

## Endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/tickets` | Create |
| GET | `/tickets` | List all (`skip`, `limit`) |
| GET | `/tickets/high-priority` | **Retrieve all tickets having High priority.** |
| GET | `/tickets/{id}` | Get by ID |
| PUT | `/tickets/{id}` | Partial update |
| DELETE | `/tickets/{id}` | Delete |

## Validation & exception handling


- `priority` must be one of: `Low`, `Medium`, `High`
- `status` must be one of: `Open`, `In Progress`, `Resolved`
- Unknown ticket ID → **HTTP 404** `{"detail": "Ticket with ID 999 not found"}`
- Invalid payload → **HTTP 422** (Pydantic), empty update → **HTTP 400**, DB errors → **HTTP 409/500**

## Run

```bash
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open the Swagger UI at http://127.0.0.1:8000/docs. By default data is stored in a local SQLite file; set `DATABASE_URL` to use another database.

Example request:

```bash
curl -X POST http://127.0.0.1:8000/tickets \
  -H "Content-Type: application/json" \
  -d '{"employee_name": "Karan Verma", "employee_email": "karan.verma@company.com", "department": "Finance", "issue_title": "Laptop not connecting to VPN", "description": "VPN client throws error 809 since this morning.", "priority": "High", "status": "Open", "assigned_to": "IT Helpdesk L1"}'

curl http://127.0.0.1:8000/tickets/high-priority
```

## Tests

```bash
pytest -v
```
