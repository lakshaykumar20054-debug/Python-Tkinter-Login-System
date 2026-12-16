# Interactive Login System Using Python Tkinter

A desktop-based login application built with **Python and Tkinter**. This project demonstrates GUI development, user input validation, password tools, login-attempt handling, and button event handling.

## Live Demo

Try the browser-based simulation: **[Open Interactive Login Demo](https://lakshaykumar20054-debug.github.io/login-demo.html)**

The live demo is a browser simulation of the desktop project. It does not connect to a real authentication service or store credentials.

## Features

- Clean dark-themed graphical user interface.
- Username and password input fields.
- Empty-field and credential validation.
- Show/hide password option.
- Password strength meter based on length, letter case, numbers, and symbols.
- Three-attempt limit enforced by a reusable, unit-tested lockout helper.
- Login and password-strength logic separated into a reusable Python module.
- Automated unit tests for valid/invalid credentials, password-strength levels, and failed-attempt lockout.
- GitHub Actions workflow that runs the unit tests on pushes and pull requests.
- Remember username option in the running application.
- Reset form and keyboard Enter support.
- Success and error feedback using message boxes.
- Responsive browser preview with a session activity log.

## Technologies Used

- Python 3
- Tkinter
- Object-Oriented Programming (OOP)
- String validation and conditional statements
- HTML, CSS and JavaScript (browser demo only)

## Project Structure

```text
Python-Tkinter-Login-System/
├── login_system.py
├── auth_logic.py
├── test_auth_logic.py
├── .github/
│   └── workflows/
│       └── tests.yml
├── README.md
└── .gitignore
```

## Requirements

- Python 3.8 or later.
- Tkinter (usually included with the standard Python installation).

No third-party Python packages are required.

## How to Run the Desktop Application

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run the application:

   ```bash
   python login_system.py
   ```

   On some systems, use `python3 login_system.py`.

## Run Automated Tests

Run the project's unit tests from the repository folder:

```bash
python -m unittest discover -v
```

GitHub Actions runs Python syntax checks and the same unit tests automatically on pushes and pull requests.

## Demo Login

Use these credentials to test the desktop application and browser preview:

| Field | Demo value |
|---|---|
| Username | `admin` |
| Password | `admin123` |

Three incorrect login attempts lock the demo session. Restart the Python application or refresh the browser preview to reset its demo session.

## What I Learned

- Creating desktop GUI applications with Tkinter.
- Organizing code with Python classes and methods.
- Working with labels, entry fields, buttons, and checkboxes.
- Reading and validating user input.
- Separating business logic from the graphical interface.
- Writing automated unit tests with Python's `unittest` framework.
- Running tests automatically with GitHub Actions.
- Building a basic password strength indicator.
- Enforcing a failed-login attempt limit with a separately tested helper.
- Handling login attempts and user feedback.
- Connecting button actions and keyboard events.

## Important Security Note

This is an educational demonstration with hard-coded demo credentials. It does **not** use a database, password hashing, HTTPS authentication, or a real authentication service. The password strength meter is a learning aid, not a security audit. Do not use this project to protect real accounts or sensitive information.

## Developer

**Lakshay Kumar** — Aspiring Data Analyst

- GitHub: [lakshaykumar20054-debug](https://github.com/lakshaykumar20054-debug)
- Portfolio: [lakshaykumar20054-debug.github.io](https://lakshaykumar20054-debug.github.io/)
