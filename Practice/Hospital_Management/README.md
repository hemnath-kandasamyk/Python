# Hospital Management System

A simple command-line Hospital Management System developed using Python and Object-Oriented Programming (OOP) principles.

This application allows users to register patients, store their details temporarily, and view registered patient information through a menu-driven interface.

## 1. Project Overview

The Hospital Management System is a Python-based mini project designed to demonstrate practical implementation of OOP concepts.

The application manages patient information using Python classes and objects. It provides a simple terminal interface for interacting with the system.

## 2. Features

- Add new patients.
- Store patient information using objects.
- Display all registered patients.
- Automatically generate patient IDs.
- Menu-driven terminal interface.
- Automated testing using pytest.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OOP | Application structure |
| Pytest | Automated testing |
| PowerShell / CMD | Application execution |

## 4. Project Structure

```text
Hospital_Management/
│
├── main.py
├── patient.py
├── hospital.py
│
├── tests/
│   └── test_hospital.py
│
├── README.md
└── .gitignore
```

### File Responsibilities

**main.py**
- Application entry point.
- Displays the menu.
- Accepts user input.
- Connects patient and hospital operations.

**patient.py**
- Defines the Patient class.
- Initializes patient information.
- Provides a method to display patient details.

**hospital.py**
- Defines the Hospital class.
- Manages patient objects.
- Adds and displays registered patients.

**tests/test_hospital.py**
- Contains automated test cases.
- Tests patient object creation.
- Tests patient registration.

## 5. Patient Information

The application stores the following details:

| Attribute | Description |
|---|---|
| Patient ID | Unique patient identifier |
| Name | Patient name |
| Age | Patient age |
| Gender | Patient gender |
| Phone | Contact number |
| Disease | Reported health issue |

## 6. OOP Concepts Implemented

**Classes and Objects**

- Patient class represents individual patients.
- Hospital class manages patient records.

**Constructors**

- `__init__()` initializes patient and hospital objects.

**Encapsulation Basics**

- Patient attributes and related methods are grouped inside the Patient class.

**Object Interaction**

- Hospital objects interact with Patient objects to manage records.

**List of Objects**

- A Python list stores multiple patient objects.

## 7. Installation and Execution

### Prerequisites

- Python 3.12 or later.
- Terminal (PowerShell or Command Prompt).

### Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Navigate to the Project

```bash
cd Hospital_Management
```

### Run the Application

```bash
python main.py
```

## 8. Application Menu

```text
Hospital Management System

1. Add Patients
2. View All Patients
3. Exit Our Program

Enter your choice:
```

### Example Patient Registration

```text
Enter your Choice: 1

Enter patient Name: Arun
Enter Patient age: 25
Enter Gender: Male
Enter Phone: 9876543210
Enter Disease: Fever

Patient added successfully!
```

## 9. Automated Testing

This project uses pytest to verify application functionality.

### Install pytest

```bash
python -m pip install pytest
```

### Run Test Cases

```bash
python -m pytest -v
```

### Testing Coverage

- Patient object creation.
- Patient attribute verification.
- Patient registration.
- Patient list verification.

## 10. Current Limitations

- Patient records are stored in memory.
- Data is lost when the application terminates.
- No database integration yet.
- No user authentication.
- Input validation can be improved.

## 11. Future Improvements

- Implement persistent storage using SQLite.
- Add patient search functionality.
- Add patient update and deletion operations.
- Implement automatic patient ID generation.
- Improve input validation and exception handling.
- Expand automated test coverage.

## 12. Learning Outcomes

Through this project, the following concepts can be practised:

- Python OOP fundamentals.
- Classes and objects.
- Constructors and instance methods.
- Object interaction.
- Python modules and imports.
- Automated testing using pytest.

---

**Project:** Hospital Management System  
**Language:** Python  
**Project Type:** Command-Line Application  
**Testing Framework:** Pytest
