"""Employee Explorer UI - Streamlit frontend for the Employee API Server."""
import pandas as pd
import streamlit as st

import api_client as api

st.set_page_config(page_title="Smart Data Explorer", page_icon="🔎", layout="wide")

GENDERS = ["Male", "Female", "Other"]
COLUMNS = ["id", "name", "email", "age", "gender", "role", "department", "salary", "experience"]


def to_df(rows):
    return pd.DataFrame(rows, columns=COLUMNS)


def show_error(err):
    st.error(err)


def employee_form(prefix: str, defaults=None):
    """Render the shared employee input fields and return the payload dict."""
    d = defaults or {}
    c1, c2 = st.columns(2)
    name = c1.text_input("Name", value=d.get("name", ""), key=f"{prefix}_name")
    email = c2.text_input("Email", value=d.get("email", ""), key=f"{prefix}_email")
    age = c1.number_input("Age", 18, 70, int(d.get("age", 25)), key=f"{prefix}_age")
    gender_val = d.get("gender", "Male")
    gender = c2.selectbox(
        "Gender", GENDERS,
        index=GENDERS.index(gender_val) if gender_val in GENDERS else 0,
        key=f"{prefix}_gender",
    )
    role = c1.text_input("Role", value=d.get("role", ""), key=f"{prefix}_role")
    department = c2.text_input("Department", value=d.get("department", ""), key=f"{prefix}_dept")
    salary = c1.number_input("Salary", 0.0, 10_000_000.0, float(d.get("salary", 30000.0)),
                             step=500.0, key=f"{prefix}_salary")
    experience = c2.number_input("Experience (years)", 0, 50, int(d.get("experience", 0)),
                                 key=f"{prefix}_exp")
    return {
        "name": name.strip(), "email": email.strip(), "age": int(age), "gender": gender,
        "role": role.strip(), "department": department.strip(),
        "salary": float(salary), "experience": int(experience),
    }


def fetch_all():
    data, err = api.get_all_employees()
    if err:
        show_error(err)
        st.stop()
    return data


def pick_employee(label, employees, key):
    options = {f"{e['id']} - {e['name']} ({e['role']})": e["id"] for e in employees}
    choice = st.selectbox(label, list(options), key=key)
    return options[choice]


# ---------------- Pages ----------------
def page_dashboard():
    st.header("📊 Dashboard")
    employees = fetch_all()
    if not employees:
        st.info("No employees found.")
        return
    df = to_df(employees)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total employees", len(df))
    c2.metric("Total departments", df["department"].nunique())
    c3.metric("Average salary", f"₹{df['salary'].mean():,.0f}")
    c4.metric("Highest salary", f"₹{df['salary'].max():,.0f}")

    st.subheader("Employees per department")
    st.bar_chart(df["department"].value_counts())

    st.subheader("Filter records")
    f1, f2, f3, f4 = st.columns(4)
    dept = f1.selectbox("Department", ["All"] + sorted(df["department"].unique()))
    role = f2.text_input("Role contains")
    min_s = f3.number_input("Min salary", 0.0, step=1000.0)
    max_s = f4.number_input("Max salary (0 = no limit)", 0.0, step=1000.0)
    if st.button("Apply filters"):
        rows, err = api.filter_employees(
            department=None if dept == "All" else dept,
            role=role, min_salary=min_s, max_salary=max_s or None,
        )
        if err:
            show_error(err)
            return
        st.caption(f"{len(rows)} matching record(s)")
        st.dataframe(to_df(rows), hide_index=True)
    else:
        st.subheader("All employee records")
        st.dataframe(df, hide_index=True)


def page_search():
    st.header("🔎 Search Employee")
    with st.form("search_form"):
        name = st.text_input("Employee name")
        submitted = st.form_submit_button("Search")
    if submitted:
        if not name.strip():
            st.warning("Please enter a name to search.")
            return
        rows, err = api.search_employees(name)
        if err:
            show_error(err)
        elif not rows:
            st.warning(f"No employees found matching '{name}'.")
        else:
            st.success(f"Found {len(rows)} employee(s).")
            st.dataframe(to_df(rows), hide_index=True)
            if len(rows) == 1:
                show_details(rows[0])


def show_details(e):
    st.subheader(f"Details: {e['name']}")
    c1, c2, c3 = st.columns(3)
    c1.write(f"**ID:** {e['id']}")
    c1.write(f"**Name:** {e['name']}")
    c1.write(f"**Email:** {e['email']}")
    c2.write(f"**Age:** {e['age']}")
    c2.write(f"**Gender:** {e['gender']}")
    c2.write(f"**Designation:** {e['role']}")
    c3.write(f"**Department:** {e['department']}")
    c3.write(f"**Salary:** ₹{e['salary']:,.0f}")
    c3.write(f"**Experience:** {e['experience']} yr(s)")


def page_details():
    st.header("👤 Employee Details")
    employees = fetch_all()
    emp_id = pick_employee("Select employee", employees, "details_pick")
    emp, err = api.get_employee(emp_id)
    if err:
        show_error(err)
    else:
        show_details(emp)


def page_add():
    st.header("➕ Add Employee")
    payload = employee_form("add")
    if st.button("Add employee", type="primary"):
        emp, err = api.add_employee(payload)
        if err:
            show_error(err)
        else:
            st.success(f"Employee '{emp['name']}' added with ID {emp['id']}.")


def page_update():
    st.header("✏️ Update Employee")
    employees = fetch_all()
    emp_id = pick_employee("Select employee to update", employees, "upd_pick")
    current, err = api.get_employee(emp_id)
    if err:
        show_error(err)
        return
    payload = employee_form(f"upd_{emp_id}", current)
    if st.button("Save changes", type="primary"):
        emp, err = api.update_employee(emp_id, payload)
        if err:
            show_error(err)
        else:
            st.success(f"Employee {emp['id']} updated.")


def page_delete():
    st.header("🗑️ Delete Employee")
    employees = fetch_all()
    emp_id = pick_employee("Select employee to delete", employees, "del_pick")
    emp, err = api.get_employee(emp_id)
    if err:
        show_error(err)
        return
    show_details(emp)
    st.warning(f"You are about to permanently delete **{emp['name']}** (ID {emp['id']}).")
    confirm = st.checkbox("Yes, I'm sure", key=f"del_confirm_{emp_id}")
    if st.button("Delete", type="primary", disabled=not confirm):
        msg, err = api.delete_employee(emp_id)
        if err:
            show_error(err)
        else:
            st.success(msg + " Refresh the selection to see the updated list.")


PAGES = {
    "Dashboard": page_dashboard,
    "Search": page_search,
    "Employee Details": page_details,
    "Add Employee": page_add,
    "Update Employee": page_update,
    "Delete Employee": page_delete,
}

st.sidebar.title("Smart Data Explorer")
st.sidebar.caption(f"API: {api.BASE_URL}")
page = st.sidebar.radio("Navigate", list(PAGES))
PAGES[page]()
