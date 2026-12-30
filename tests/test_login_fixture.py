import subprocess
import sys
import unittest

from tests.helpers import LOGIN_APP_FIXTURE


class TestLoginAppFixture(unittest.TestCase):
    def test_fixture_test_suite_passes_offline(self) -> None:
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "unittest",
                "discover",
                "-s",
                str(LOGIN_APP_FIXTURE / "tests"),
                "-t",
                str(LOGIN_APP_FIXTURE),
                "-v",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("test_login_rejects_incorrect_password", result.stderr)
