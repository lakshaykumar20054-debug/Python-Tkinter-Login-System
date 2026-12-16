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


class LoginAttemptGuard:
    """Track failed demo logins and enforce a fixed attempt limit."""

    def __init__(self, max_attempts: int = 3):
        if max_attempts < 1:
            raise ValueError("max_attempts must be at least 1")
        self.max_attempts = max_attempts
        self.failed_attempts = 0

    @property
    def locked(self) -> bool:
        return self.failed_attempts >= self.max_attempts

    def register_failure(self) -> int:
        """Record one failure and return remaining attempts (zero when locked)."""
        if not self.locked:
            self.failed_attempts += 1
        return max(0, self.max_attempts - self.failed_attempts)
