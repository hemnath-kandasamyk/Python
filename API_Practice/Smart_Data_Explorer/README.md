# Smart Data Explorer

Two independent Python apps talking through a REST API.

- **Employee_API_Server** – FastAPI backend (CRUD, search, filter, JSON storage)
- **Employee_Explorer_UI** – Streamlit frontend (dashboard, search, add/update/delete)

> The UI never reads `employees.json`. Everything goes through the API.

## Setup

```bash
pip install fastapi uvicorn "pydantic[email]" requests streamlit pandas
```

## Run (two terminals)

```bash
# Terminal 1 - backend
cd Employee_API_Server
uvicorn main:app --reload
# http://127.0.0.1:8000  |  Swagger: http://127.0.0.1:8000/docs

# Terminal 2 - frontend
cd Employee_Explorer_UI
streamlit run app.py
# http://localhost:8501
```

To point the UI at a different backend: set `EMPLOYEE_API_URL` (default `http://127.0.0.1:8000`).

## Docs

- [API documentation](docs/API_DOCUMENTATION.md)
- [Architecture](docs/ARCHITECTURE.md)

*Two independent applications, one communication bridge — REST API.*
