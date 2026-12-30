import unittest

from api.login import handle_login


class TestLogin(unittest.TestCase):
    def test_login_rejects_incorrect_password(self) -> None:
        status, payload = handle_login("alice", "wrong-password")
        self.assertEqual(status, 401)
        self.assertEqual(payload, {"error": "Invalid credentials"})

    def test_login_rejects_unknown_user(self) -> None:
        status, payload = handle_login("unknown", "secret123")
        self.assertEqual(status, 401)
        self.assertEqual(payload, {"error": "Invalid credentials"})

    def test_login_succeeds_with_valid_credentials(self) -> None:
        status, payload = handle_login("alice", "secret123")
        self.assertEqual(status, 200)
        self.assertEqual(
            payload,
            {"message": "Login successful", "user": "alice"},
        )
