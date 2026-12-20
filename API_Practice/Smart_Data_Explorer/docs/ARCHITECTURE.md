# Architecture

```text
USER -> Streamlit UI (app.py -> api_client.py) --HTTP/JSON--> FastAPI (main.py -> database.py) -> employees.json
```

- **Client–server**: two separate processes, started independently.
- **Rule**: the frontend never opens `employees.json`; only `api_client.py` talks to the backend.
- **Layers (backend)**: endpoints (`main.py`) → validation (`models.py`) → storage (`database.py`).
- **Errors**: backend returns `{status, message}` with proper HTTP codes; the client maps them to friendly UI messages and handles connection errors, timeouts and invalid JSON.
- **Route order**: `/employees/search` and `/employees/filter` are declared before `/employees/{employee_id}` so they aren't parsed as IDs.
- **Next steps**: API key / JWT auth, SQLite, pagination, pytest, Docker.
