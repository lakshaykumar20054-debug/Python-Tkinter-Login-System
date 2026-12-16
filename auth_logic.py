"""Pure authentication-demo helpers for the Tkinter login project.

This is intentionally a local educational demo, not production authentication.
"""

DEMO_USERNAME = "admin"
DEMO_PASSWORD = "admin123"


def check_credentials(username: str, password: str) -> bool:
    """Return whether the supplied values match the documented demo account."""
    return username.strip() == DEMO_USERNAME and password == DEMO_PASSWORD


def password_strength(password: str) -> tuple[str, int]:
    """Return a simple learning-oriented strength label and score (0–5)."""
    if not password:
        return "Not entered", 0

    score = sum((
        len(password) >= 8,
        any(char.islower() for char in password),
        any(char.isupper() for char in password),
        any(char.isdigit() for char in password),
        any(not char.isalnum() for char in password),
    ))

    if score <= 2:
        return "Weak", score
    if score <= 4:
        return "Medium", score
    return "Strong", score
