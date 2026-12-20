# Employee Explorer UI

Streamlit frontend for Smart Data Explorer. Start the backend first.

```bash
pip install -r requirements.txt
streamlit run app.py
```

Set `EMPLOYEE_API_URL` to change the backend address (default `http://127.0.0.1:8000`).

| File | Responsibility |
|---|---|
| app.py | Streamlit pages (dashboard, search, add, update, delete) |
| api_client.py | All HTTP calls and error translation (connection, timeout, 4xx/5xx, invalid JSON) |
