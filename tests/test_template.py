"""Render the template and validate its public defaults and uv workflow."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest

from cookiecutter.main import cookiecutter


ROOT = Path(__file__).resolve().parents[1]
TEST_PYTHON = os.environ.get(
    "TEST_PYTHON", f"{sys.version_info.major}.{sys.version_info.minor}"
)


class TemplateTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory(
            prefix="uv-template-test-"
        )
        self.addCleanup(self.temporary_directory.cleanup)

    def render(self, **context):
        return Path(
            cookiecutter(
                str(ROOT),
                no_input=True,
                output_dir=self.temporary_directory.name,
                extra_context=context,
            )
        )

    def run_command(self, project, *command):
        environment = os.environ.copy()
        environment.pop("VIRTUAL_ENV", None)
        result = subprocess.run(
            command,
            cwd=project,
            env=environment,
            text=True,
            encoding="utf-8",
            capture_output=True,
        )
        self.assertEqual(
            result.returncode,
            0,
            f"{command!r}\n{result.stdout}\n{result.stderr}",
        )
        return result.stdout

    def test_generic_defaults(self):
        defaults = json.loads((ROOT / "cookiecutter.json").read_text(encoding="utf-8"))
        self.assertEqual(defaults["full_name"], "Your Name")
        self.assertEqual(defaults["email"], "you@example.com")
        self.assertEqual(defaults["github_username"], "your-github-username")

        project = self.render()
        metadata = tomllib.loads((project / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(metadata["project"]["name"], "name-of-your-science-project")
        self.assertEqual(metadata["project"]["requires-python"], ">=3.13")
        self.assertFalse(metadata["tool"]["uv"]["package"])
        self.assertEqual(
            (project / ".python-version").read_text(encoding="utf-8").strip(), "3.13"
        )
        self.assertFalse((project / "uv.lock").exists())
        self.assertFalse((project / "requirements.txt").exists())
        self.assertIn("Your Name", (project / "LICENSE.md").read_text(encoding="utf-8"))
        self.assertIn(
            "github.com/your-github-username/",
            (project / "CITATION.md").read_text(encoding="utf-8"),
        )

    def test_custom_metadata_and_uv_workflow(self):
        description = 'A "quoted" project by García at C:\\Projects'
        project = self.render(
            project_name="Public Research",
            project_short_description=description,
            python_version=TEST_PYTHON,
            full_name="Example Researcher",
            github_username="example-researcher",
        )
        metadata = tomllib.loads((project / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(metadata["project"]["name"], "public-research")
        self.assertEqual(metadata["project"]["description"], description)
        self.assertEqual(metadata["project"]["requires-python"], f">={TEST_PYTHON}")
        self.assertEqual(
            (project / ".python-version").read_text(encoding="utf-8").strip(),
            TEST_PYTHON,
        )
        self.assertNotIn("{{", (project / "README.md").read_text(encoding="utf-8"))

        self.run_command(project, "uv", "sync")
        self.assertTrue((project / ".venv").is_dir())
        lockfile = project / "uv.lock"
        self.assertTrue(lockfile.is_file())
        original_lock = lockfile.read_bytes()
        self.run_command(project, "uv", "sync", "--locked")
        self.assertEqual(lockfile.read_bytes(), original_lock)

        output = self.run_command(
            project,
            "uv", "run", "--locked", "python", "-c",
            "import json, sys; print(json.dumps(list(sys.version_info[:2])))",
        )
        self.assertEqual(json.loads(output), [int(part) for part in TEST_PYTHON.split(".")])

    def test_secret_and_environment_ignores(self):
        project = self.render()
        self.run_command(project, "git", "init", "--quiet")
        candidates = [
            ".env",
            ".env.local",
            "config/.env.production",
            "private.pem",
            "config/private.key",
            "certificate.p12",
            "certificate.pfx",
            "id_rsa",
            "id_ed25519",
            ".venv/Lib/site-packages/example.py",
            "src/__pycache__/example.pyc",
            ".env.example",
            "config/.env.example",
            "uv.lock",
            ".python-version",
            "pyproject.toml",
        ]
        # Check both the maintainer repository and a standalone generated project.
        for directory in (ROOT, project):
            with self.subTest(directory=directory):
                ignored = self.run_command(
                    directory, "git", "check-ignore", "--no-index", "--", *candidates
                ).splitlines()
                self.assertEqual(set(ignored), set(candidates[:11]))


if __name__ == "__main__":
    unittest.main()
