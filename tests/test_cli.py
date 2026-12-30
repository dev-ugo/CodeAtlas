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

    def test_index_dispatches_to_command_handler(self) -> None:
        result = self.run_cli("index", "https://github.com/owner/repo")
        self.assertEqual(result.returncode, 1)
        self.assertIn("index", result.stderr)

    def test_ask_dispatches_to_command_handler(self) -> None:
        result = self.run_cli("ask", "How does login work?")
        self.assertEqual(result.returncode, 1)
        self.assertIn("ask", result.stderr)
