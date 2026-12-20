# Employee API Server

FastAPI backend for Smart Data Explorer.

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Swagger UI: http://127.0.0.1:8000/docs

| File | Responsibility |
|---|---|
| main.py | FastAPI endpoints and error handlers |
| models.py | Pydantic request/response models and validation |
| database.py | Read/write operations on employees.json |
| employees.json | 120 sample employee records |
