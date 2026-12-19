"""check-install against throwaway home folders. Run: python3 -I -m unittest discover -s tests/tools -p 'test_*.py'"""
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("runtime_sync", REPO / "tools" / "runtime_sync.py")
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)


def install_claude(home: Path) -> None:
    (home / ".claude" / "skills").mkdir(parents=True)
    (home / ".claude" / "agents").mkdir(parents=True)
    (home / ".claude" / "CLAUDE.md").write_text(f"@{REPO / 'foundation.md'}\n\n# Claude Code on this machine\n")
    for s in rs.SKILLS:
        os.symlink(REPO / "skills" / s, home / ".claude" / "skills" / s)
    for name in ("system-integrity-reviewer", "finding-refuter"):
        os.symlink(REPO / "agents" / "claude" / f"{name}.md", home / ".claude" / "agents" / f"{name}.md")


class CheckInstall(unittest.TestCase):
    def test_claude_only_machine_passes_when_only_claude_is_checked(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            install_claude(home)
            self.assertEqual(rs.check_install(home, runtimes=("claude",)), [])

    def test_default_still_checks_codex(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            install_claude(home)
            problems = rs.check_install(home)
            self.assertTrue(any(".codex" in p for p in problems), problems)

    def test_claude_check_still_catches_a_missing_agent(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            install_claude(home)
            (home / ".claude" / "agents" / "finding-refuter.md").unlink()
            problems = rs.check_install(home, runtimes=("claude",))
            self.assertTrue(any("finding-refuter" in p for p in problems), problems)

    def test_claude_check_still_catches_a_missing_import(self):
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            install_claude(home)
            (home / ".claude" / "CLAUDE.md").write_text("# Claude Code on this machine\n")
            problems = rs.check_install(home, runtimes=("claude",))
            self.assertTrue(any("doesn't import" in p for p in problems), problems)

    def test_tilde_import_and_relative_links_are_accepted(self):
        # Claude Code supports @~/ imports; a clone under the home folder may be imported that way.
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            install_claude(home)
            os.symlink(REPO, home / "es")
            (home / ".claude" / "CLAUDE.md").write_text("@~/es/foundation.md\n")
            link = home / ".claude" / "skills" / "sensemaking"
            link.unlink()
            os.symlink(os.path.relpath(REPO / "skills" / "sensemaking", link.parent.resolve()), link)
            self.assertEqual(rs.check_install(home, runtimes=("claude",)), [])

    def test_unknown_runtime_is_refused(self):
        with self.assertRaises(ValueError):
            rs.check_install(Path("/nonexistent"), runtimes=("gemini",))


if __name__ == "__main__":
    unittest.main()
