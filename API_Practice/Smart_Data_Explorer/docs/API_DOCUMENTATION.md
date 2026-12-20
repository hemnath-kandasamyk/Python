# API Documentation

Base URL: `http://127.0.0.1:8000` · Interactive docs: `/docs`

| Method | Endpoint | Description | Success |
|---|---|---|---|
| GET | `/employees` | All employees | 200 |
| GET | `/employees/{id}` | One employee | 200 |
| GET | `/employees/search?name=` | Case-insensitive partial name search | 200 |
| GET | `/employees/filter?department=&role=&min_salary=&max_salary=` | Filter employees | 200 |
| POST | `/employees` | Create (ID auto-generated) | 201 |
| PUT | `/employees/{id}` | Update | 200 |
| DELETE | `/employees/{id}` | Delete | 200 |

## Employee fields

`name`, `email` (valid email, unique), `age` (18-70), `gender`, `role`, `department`, `salary` (> 0), `experience` (0-50).

## Example

```bash
curl -X POST http://127.0.0.1:8000/employees -H "Content-Type: application/json" -d '{
  "name": "Arun", "email": "arun@example.com", "age": 24, "gender": "Male",
  "role": "Backend Developer", "department": "IT", "salary": 55000, "experience": 2
}'
```

## Error format

```json
{ "status": "error", "message": "Employee with id 999 not found" }
```

| Code | Meaning |
|---|---|
| 400 | Bad request (duplicate email, min_salary > max_salary) |
| 404 | Employee not found |
| 422 | Validation error (response includes an `errors` list) |
| 500 | Internal error (details are logged, never returned) |
