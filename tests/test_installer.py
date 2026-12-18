import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

INSTALLER = Path(__file__).resolve().parents[1]/"install.py"

class InstallerTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)/"path with spaces"
        self.skills = self.base/"skills"
        self.home = self.base/"codex"

    def run_install(self, *args, expected=0):
        result = subprocess.run([sys.executable, str(INSTALLER),
            "--skills-dir", str(self.skills), "--codex-home", str(self.home),
            *args], capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stdout+result.stderr)
        return result

    def test_dry_run(self):
        self.run_install("--dry-run", "--with-agents")
        self.assertFalse(self.base.exists())

    def test_install_and_rerun(self):
        self.run_install("--with-agents")
        self.assertEqual(len(list(self.skills.glob("*/SKILL.md"))), 6)
        self.assertTrue((self.skills/"yib-debugger"/"SKILL.md").is_file())
        self.assertTrue((self.home/"AGENTS.md").is_file())
        self.assertIn("UNCHANGED", self.run_install("--with-agents").stdout)

    def test_default_no_agents(self):
        self.run_install()
        self.assertFalse(self.home.exists())

    def test_skill_conflict_preflight(self):
        target = self.skills/"yib-quality-gate"
        target.mkdir(parents=True)
        (target/"SKILL.md").write_text("Keep me")
        self.run_install(expected=1)
        self.assertEqual((target/"SKILL.md").read_text(), "Keep me")
        self.assertEqual(len(list(self.skills.iterdir())), 1)

    def test_agents_conflict_preflight(self):
        self.home.mkdir(parents=True)
        (self.home/"AGENTS.md").write_text("Keep me")
        self.run_install("--with-agents", expected=1)
        self.assertEqual((self.home/"AGENTS.md").read_text(), "Keep me")
        self.assertFalse(self.skills.exists())

    def test_override_conflict(self):
        self.home.mkdir(parents=True)
        (self.home/"AGENTS.override.md").write_text("override")
        self.run_install("--with-agents", expected=1)
        self.assertFalse(self.skills.exists())

if __name__ == "__main__":
    unittest.main()
