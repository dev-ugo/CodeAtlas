from pathlib import Path
import subprocess
import sys
import unittest

CODEATLAS_BIN = Path(sys.executable).parent / "codeatlas"


class TestCLI(unittest.TestCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        self.assertTrue(
            CODEATLAS_BIN.is_file(),
            f"Expected installed CLI script at {CODEATLAS_BIN}",
        )
        return subprocess.run(
            [str(CODEATLAS_BIN), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_help_lists_subcommands(self) -> None:
        result = self.run_cli("--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("index", result.stdout)
        self.assertIn("ask", result.stdout)

    def test_index_help(self) -> None:
        result = self.run_cli("index", "--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("repository_url", result.stdout)

    def test_ask_help(self) -> None:
        result = self.run_cli("ask", "--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("question", result.stdout)
