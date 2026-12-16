import unittest

from auth_logic import check_credentials, password_strength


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
        self.assertEqual(password_strength("abc"), ("Weak", 2))

    def test_medium_password(self):
        self.assertEqual(password_strength("Password1"), ("Medium", 4))

    def test_strong_password(self):
        self.assertEqual(password_strength("Strong@123"), ("Strong", 5))


if __name__ == "__main__":
    unittest.main()
