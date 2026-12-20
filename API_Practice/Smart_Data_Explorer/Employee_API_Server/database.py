"""Data access layer: all reads/writes of employees.json happen here."""
import json
import threading
from pathlib import Path
from typing import Dict, List, Optional

DATA_FILE = Path(__file__).parent / "employees.json"
_lock = threading.Lock()


def _load() -> List[Dict]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save(employees: List[Dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(employees, f, indent=4)


def get_all() -> List[Dict]:
    with _lock:
        return _load()


def get_by_id(employee_id: int) -> Optional[Dict]:
    with _lock:
        return next((e for e in _load() if e["id"] == employee_id), None)


def search_by_name(name: str) -> List[Dict]:
    needle = name.strip().lower()
    with _lock:
        return [e for e in _load() if needle in e["name"].lower()]


def filter_employees(
    department: Optional[str] = None,
    role: Optional[str] = None,
    min_salary: Optional[float] = None,
    max_salary: Optional[float] = None,
) -> List[Dict]:
    with _lock:
        results = _load()
    if department:
        results = [e for e in results if e["department"].lower() == department.strip().lower()]
    if role:
        results = [e for e in results if role.strip().lower() in e["role"].lower()]
    if min_salary is not None:
        results = [e for e in results if e["salary"] >= min_salary]
    if max_salary is not None:
        results = [e for e in results if e["salary"] <= max_salary]
    return results


def email_exists(email: str, exclude_id: Optional[int] = None) -> bool:
    with _lock:
        return any(
            e["email"].lower() == email.lower() and e["id"] != exclude_id
            for e in _load()
        )


def create(data: Dict) -> Dict:
    with _lock:
        employees = _load()
        new_id = max((e["id"] for e in employees), default=0) + 1
        employee = {"id": new_id, **data}
        employees.append(employee)
        _save(employees)
        return employee


def update(employee_id: int, data: Dict) -> Optional[Dict]:
    with _lock:
        employees = _load()
        for i, e in enumerate(employees):
            if e["id"] == employee_id:
                employees[i] = {"id": employee_id, **data}
                _save(employees)
                return employees[i]
    return None


def delete(employee_id: int) -> bool:
    with _lock:
        employees = _load()
        remaining = [e for e in employees if e["id"] != employee_id]
        if len(remaining) == len(employees):
            return False
        _save(remaining)
        return True
