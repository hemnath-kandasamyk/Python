"""HTTP client for the Employee API Server.

Every function returns (data, error). Exactly one of them is None.
The UI never touches the backend's JSON file - only these API calls.
"""
import os
from typing import Any, Dict, List, Optional, Tuple

import requests

BASE_URL = os.getenv("EMPLOYEE_API_URL", "http://127.0.0.1:8000")
TIMEOUT = 5  # seconds


def _request(method: str, path: str, **kwargs) -> Tuple[Optional[Any], Optional[str]]:
    url = f"{BASE_URL}{path}"
    try:
        resp = requests.request(method, url, timeout=TIMEOUT, **kwargs)
    except requests.exceptions.ConnectionError:
        return None, "Cannot connect to the API server. Is the backend running on " + BASE_URL + "?"
    except requests.exceptions.Timeout:
        return None, "The request timed out. Please try again."
    except requests.exceptions.RequestException:
        return None, "Something went wrong while contacting the API server."

    try:
        body = resp.json()
    except ValueError:
        return None, f"The server returned an invalid response (HTTP {resp.status_code})."

    if resp.status_code >= 400:
        return None, _error_message(resp.status_code, body)
    return body, None


def _error_message(status_code: int, body: Dict) -> str:
    if status_code == 404:
        return body.get("message", "Employee not found.")
    if status_code == 422:
        details = "; ".join(f"{e['field']}: {e['message']}" for e in body.get("errors", []))
        return "Invalid information submitted. " + details
    if status_code == 400:
        return body.get("message", "Bad request.")
    if status_code >= 500:
        return "The server hit an internal error. Please try again later."
    return body.get("message", f"Request failed (HTTP {status_code}).")


def get_all_employees() -> Tuple[Optional[List[Dict]], Optional[str]]:
    body, err = _request("GET", "/employees")
    return (body["data"], None) if body else (None, err)


def get_employee(employee_id: int) -> Tuple[Optional[Dict], Optional[str]]:
    body, err = _request("GET", f"/employees/{employee_id}")
    return (body["data"], None) if body else (None, err)


def search_employees(name: str) -> Tuple[Optional[List[Dict]], Optional[str]]:
    body, err = _request("GET", "/employees/search", params={"name": name})
    return (body["data"], None) if body else (None, err)


def filter_employees(department=None, role=None, min_salary=None, max_salary=None):
    params = {
        k: v
        for k, v in {
            "department": department,
            "role": role,
            "min_salary": min_salary,
            "max_salary": max_salary,
        }.items()
        if v not in (None, "", 0)
    }
    body, err = _request("GET", "/employees/filter", params=params)
    return (body["data"], None) if body else (None, err)


def add_employee(payload: Dict) -> Tuple[Optional[Dict], Optional[str]]:
    body, err = _request("POST", "/employees", json=payload)
    return (body["data"], None) if body else (None, err)


def update_employee(employee_id: int, payload: Dict) -> Tuple[Optional[Dict], Optional[str]]:
    body, err = _request("PUT", f"/employees/{employee_id}", json=payload)
    return (body["data"], None) if body else (None, err)


def delete_employee(employee_id: int) -> Tuple[Optional[str], Optional[str]]:
    body, err = _request("DELETE", f"/employees/{employee_id}")
    return (body["message"], None) if body else (None, err)
