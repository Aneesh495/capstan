"""Catalog version is tied to the checkout, not the calling Git process."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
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

        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            checkout = root / "catalog"
            other = root / "caller"
            for directory, label in ((checkout, "Catalog fixture"), (other, "Caller fixture")):
                directory.mkdir()
                git(directory, "init", "--quiet")
                git(directory, "-c", "user.name=Catalog test", "-c", "user.email=test@example.com",
                    "-c", "commit.gpgsign=false", "commit", "--quiet", "--allow-empty", "-m", label)
            script = checkout / "scripts" / "config_version.sh"
            script.parent.mkdir()
            shutil.copy2(ROOT / "scripts" / script.name, script)

            expected = git(checkout, "rev-parse", "--short", "HEAD")
            other_head = git(other, "rev-parse", "--short", "HEAD")
            self.assertNotEqual(expected, other_head)
            caller_env = {**git_env, "GIT_DIR": str(other / ".git"), "GIT_WORK_TREE": str(other)}
            actual = subprocess.check_output([str(script)], cwd=other, text=True, env=caller_env).strip()
            self.assertEqual(actual, expected)

            # An extracted archive has no checkout metadata; even inside a
            # different repository it must use the documented timestamp fallback.
            archive_script = other / "archive" / "scripts" / script.name
            archive_script.parent.mkdir(parents=True)
            shutil.copy2(script, archive_script)
            before = int(time.time())
            fallback = subprocess.check_output(
                [str(archive_script)], cwd=other, text=True, env=caller_env
            ).strip()
            self.assertGreaterEqual(int(fallback), before)
            self.assertLessEqual(int(fallback), int(time.time()))
