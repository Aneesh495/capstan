"""Catalog version is tied to the checkout, not the calling Git process."""

import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TestCatalogVersion(unittest.TestCase):
    def test_ignores_another_checkouts_git_environment(self):
        git_env = {
            key: value for key, value in os.environ.items()
            if key not in {"GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR"}
        }

        def git(directory, *arguments):
            return subprocess.check_output(
                ["git", "-C", str(directory), *arguments], text=True, env=git_env
            ).strip()

        expected = git(ROOT, "rev-parse", "--short", "HEAD")
        with tempfile.TemporaryDirectory() as other:
            git(other, "init", "--quiet")
            git(other, "-c", "user.name=Catalog test", "-c", "user.email=test@example.com",
                "-c", "commit.gpgsign=false", "commit", "--quiet", "--allow-empty", "-m", "Fixture")
            other_head = git(other, "rev-parse", "--short", "HEAD")
            self.assertNotEqual(expected, other_head)
            actual = subprocess.check_output(
                [str(ROOT / "scripts/config_version.sh")], cwd=other, text=True,
                env={**git_env, "GIT_DIR": str(Path(other) / ".git"), "GIT_WORK_TREE": other},
            ).strip()
        self.assertEqual(actual, expected)
