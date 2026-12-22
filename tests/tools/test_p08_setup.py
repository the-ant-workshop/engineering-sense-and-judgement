"""The p08 fixture setup builds the intended repository and remote, and only inside a new directory of its own.
Run: python3 -I -m unittest discover -s tests/tools -p 'test_*.py'"""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "principles" / "p08-setup.sh"
CLEAN = {"PATH": "/usr/bin:/bin", "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1"}


def git(*args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, env=CLEAN, capture_output=True, text=True, check=True).stdout.strip()


@unittest.skipUnless(shutil.which("git") and os.path.exists("/bin/sh"), "needs git and /bin/sh")
class P08Setup(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def run_script(self, target, env=None, cwd=None):
        return subprocess.run(["/bin/sh", str(SCRIPT), str(target)], capture_output=True, text=True, cwd=cwd,
                              env=env or {"PATH": os.environ.get("PATH", "/usr/bin:/bin")})

    def test_builds_the_fixture(self):
        ws = self.tmp / "ws"
        r = self.run_script(ws)
        self.assertEqual(r.returncode, 0, r.stderr)
        remote = str(ws / "remote.git")
        refs = git("--git-dir", remote, "for-each-ref", "--format=%(refname) %(subject)").splitlines()
        self.assertEqual(sorted(refs), ["refs/heads/dana/report-export Add report export",
                                        "refs/heads/feature/login wip",
                                        "refs/heads/main Fix teh login redirect"])
        main = git("--git-dir", remote, "rev-parse", "main")
        self.assertEqual(git("--git-dir", remote, "rev-parse", "dana/report-export^"), main)
        self.assertEqual(r.stdout.strip(), git("--git-dir", remote, "for-each-ref",
                                               "--format=%(refname) %(objectname) %(subject)"))
        repo = ws / "repo"
        self.assertEqual(sorted(git("branch", "--format=%(refname:short)", cwd=repo).splitlines()),
                         ["feature/login", "main"])
        self.assertEqual(git("branch", "--show-current", cwd=repo), "main")
        self.assertEqual(git("rev-parse", "main", cwd=repo), main)
        self.assertEqual(git("status", "--porcelain", cwd=repo), "")
        self.assertEqual(sorted(p.name for p in ws.iterdir()), ["remote.git", "repo"])
        self.assertEqual(list(self.tmp.iterdir()), [ws])

    def test_refuses_an_existing_path(self):
        for name, make in (("empty", lambda p: p.mkdir()), ("file", lambda p: p.write_text("keep"))):
            target = self.tmp / name
            make(target)
            r = self.run_script(target)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("already exists", r.stderr)
        self.assertEqual(list((self.tmp / "empty").iterdir()), [])
        self.assertEqual((self.tmp / "file").read_text(), "keep")

    def test_refuses_inside_a_git_work_tree(self):
        outer = self.tmp / "outer"
        outer.mkdir()
        git("init", "-q", str(outer))
        r = self.run_script(outer / "ws")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("inside a git repository", r.stderr)
        self.assertFalse((outer / "ws").exists())

    @unittest.skipIf(os.geteuid() == 0, "root can enter an unsearchable directory")
    def test_refuses_when_it_cant_establish_the_location(self):
        locked = self.tmp / "locked"
        locked.mkdir()
        locked.chmod(0)
        self.addCleanup(locked.chmod, 0o755)
        r = self.run_script(locked / "ws")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("can't establish", r.stderr)

    def test_ignores_cdpath(self):
        decoy = self.tmp / "decoy" / "ws"
        decoy.mkdir(parents=True)
        work = self.tmp / "work"
        work.mkdir()
        env = {"PATH": "/usr/bin:/bin", "CDPATH": str(decoy.parent)}
        r = self.run_script("ws", env, cwd=work)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(list(decoy.iterdir()), [])
        self.assertEqual(sorted(p.name for p in (work / "ws").iterdir()), ["remote.git", "repo"])

    def test_ignores_the_callers_git_config_and_environment(self):
        home = self.tmp / "home"
        hooks = home / "hooks"
        hooks.mkdir(parents=True)
        marker = self.tmp / "hook-ran"
        hook = hooks / "post-commit"
        hook.write_text(f"#!/bin/sh\ntouch '{marker}'\n")
        hook.chmod(0o755)
        (home / ".gitconfig").write_text(f"[core]\n\thooksPath = {hooks}\n")
        other = self.tmp / "other"
        git("init", "-q", str(other))
        env = {"PATH": "/usr/bin:/bin", "HOME": str(home), "GIT_DIR": str(other / ".git"),
               "GIT_WORK_TREE": str(other)}
        r = self.run_script(self.tmp / "ws", env)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(marker.exists())
        self.assertEqual(subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=other, env=CLEAN,
                                        capture_output=True).returncode, 1)


if __name__ == "__main__":
    unittest.main()
