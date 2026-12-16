import unittest

from auth_logic import LoginAttemptGuard, check_credentials, password_strength


class LoginLogicTests(unittest.TestCase):
    def test_valid_demo_credentials(self):
        self.assertTrue(check_credentials("admin", "admin123"))

    def test_username_is_trimmed(self):
        self.assertTrue(check_credentials("  admin  ", "admin123"))

    def test_wrong_username_is_rejected(self):
        self.assertFalse(check_credentials("lakshay", "admin123"))

    def test_wrong_password_is_rejected(self):
        self.assertFalse(check_credentials("admin", "wrong"))

    def test_empty_password_has_no_strength(self):
        self.assertEqual(password_strength(""), ("Not entered", 0))

    def test_weak_password(self):
        self.assertEqual(password_strength("abc"), ("Weak", 1))

    def test_medium_password(self):
        self.assertEqual(password_strength("Password1"), ("Medium", 4))

    def test_strong_password(self):
        self.assertEqual(password_strength("Strong@123"), ("Strong", 5))

    def test_attempt_guard_counts_remaining_attempts(self):
        guard = LoginAttemptGuard(3)
        self.assertFalse(guard.locked)
        self.assertEqual(guard.register_failure(), 2)
        self.assertEqual(guard.register_failure(), 1)
        self.assertEqual(guard.register_failure(), 0)
        self.assertTrue(guard.locked)

    def test_attempt_guard_stays_locked_after_limit(self):
        guard = LoginAttemptGuard(2)
        guard.register_failure()
        guard.register_failure()
        self.assertEqual(guard.register_failure(), 0)
        self.assertEqual(guard.failed_attempts, 2)

    def test_attempt_guard_rejects_invalid_limit(self):
        with self.assertRaises(ValueError):
            LoginAttemptGuard(0)


if __name__ == "__main__":
    unittest.main()
