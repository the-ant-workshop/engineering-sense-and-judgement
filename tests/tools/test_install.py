"""Filesystem tests only. Every invocation uses a disposable home and project."""
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[2]
INSTALL = REPO / "tools/install.py"
SKILLS = ("natural-technical-language", "sensemaking", "system-integrity", "technical-lead")
PREVIOUS = ("v1.2.0", "v1.3.0")  # releases an existing installation updates from


class Installer(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="engineering sense ")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.home = self.root / "home"
        self.project = self.root / "project"
        self.home.mkdir()
        self.project.mkdir()
        self.env = {"HOME": str(self.home), "PATH": os.defpath,
                    "CLAUDE_CONFIG_DIR": str(self.home / "claude custom"),
                    "CODEX_HOME": str(self.home / "codex custom")}
        self.runtime, self.scope = "codex", "user"
        self.install = INSTALL

    @property
    def state(self):
        return self.home / ".engineering-sense"

    def run_cli(self, action, *flags, inject=None, expected=0):
        args = [action, "--runtime", self.runtime, "--scope", self.scope]
        if self.scope == "project":
            args.extend(["--project", str(self.project)])
        if inject:
            command = ["-c", """
import importlib.util, os, sys
file, failure, *sys.argv = sys.argv[1:]
spec = importlib.util.spec_from_file_location('install', file)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
original = mod.set_path
if failure == 'invalid-plan':
    make_plan = mod.make_plan
    def invalid_plan(target, action, requested):
        ops = make_plan(target, action, requested)
        outside = target.state.parent / "unmanaged.txt"
        return [[str(outside), None, mod.blob(b"foreign")], *ops]
    mod.make_plan = invalid_plan
if failure == 'during-stage':
    fsync = mod.os.fsync
    def edit_after_sync(fd):
        fsync(fd)
        import pathlib
        target = pathlib.Path(os.environ["CODEX_HOME"]) / "AGENTS.md"
        if list(target.parent.glob(".engineering-sense-*.tmp")):
            target.write_bytes(b"# User\\nEdited during staging\\n")
    mod.os.fsync = edit_after_sync
def failing(*args):
    original(*args)
    if args[2] is not None and "bytes" in args[2]:
        if failure == 'kill':
            os._exit(47)
        if failure == 'error':
            raise OSError('injected write failure')
mod.set_path = failing
sys.argv.insert(0, file)
mod.main()
""", str(self.install), inject]
        else:
            command = [str(self.install)]
        proc = subprocess.run([sys.executable, "-IB", *command, *args, *flags], env=self.env,
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, expected, proc.stdout + proc.stderr)
        return proc.stdout + proc.stderr

    def preview(self, action, *args):
        return re.search(r"[Pp]lan ID: ([a-f0-9]+)", self.run_cli(action, *args))[1]

    def apply(self, action, *args):
        return self.run_cli(action, *args, "--apply", self.preview(action, *args))

    def put(self, path, data):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def snapshot(self):
        return {p.relative_to(self.root): p.read_bytes() if p.is_file() else None
                for p in self.root.rglob("*") if not p.is_relative_to(self.state)}

    def test_all_profiles_from_clean_homes(self):
        for runtime in ("claude", "codex"):
            for scope in ("user", "project"):
                self.runtime, self.scope = runtime, scope
                for skill in (*SKILLS, None):
                    with self.subTest(runtime=runtime, scope=scope, skill=skill):
                        flags = ("--skill", skill) if skill else ("--all",)
                        initial = self.snapshot()
                        preview = self.preview("install", *flags)
                        self.assertEqual(self.snapshot(), initial)
                        self.run_cli("install", *flags, "--apply", preview)
                        config = ((self.project / (".claude" if runtime == "claude" else ".codex"))
                                  if scope == "project" else Path(self.env[
                                      "CLAUDE_CONFIG_DIR" if runtime == "claude" else "CODEX_HOME"]))
                        skills = (config / "skills" if runtime == "claude" else
                                  (self.project if scope == "project" else self.home) / ".agents/skills")
                        self.assertEqual({p.name for p in skills.iterdir()}, {skill} if skill else set(SKILLS))
                        for folder in skills.iterdir():
                            for source in (REPO / "skills" / folder.name).rglob("*"):
                                if source.is_file():
                                    self.assertEqual((folder / source.relative_to(REPO / "skills" / folder.name)).read_bytes(), source.read_bytes())
                        instructions = (config / "rules/engineering-sense.md" if runtime == "claude"
                                        else (self.project if scope == "project" else config) / "AGENTS.md")
                        self.assertIn((REPO / "foundation.md").read_bytes().strip(), instructions.read_bytes())
                        roles = list((config / "agents").glob("*"))
                        self.assertEqual(len(roles), 0 if skill else 2)
                        for role in roles:
                            self.assertEqual(role.read_bytes(), (REPO / "agents" / runtime / role.name).read_bytes())
                        self.assertIn("No changes.", self.run_cli("install", *flags))
                        self.assertIn("No changes.", self.run_cli("status"))
                        self.apply("remove")
                        self.assertEqual(self.snapshot(), initial)

    def test_updates_an_installation_of_a_previous_release(self):
        for release in PREVIOUS:
            with self.subTest(release=release):
                self.check_update_from(release)

    def check_update_from(self, release):
        archive = subprocess.run(["git", "-C", str(REPO), "archive", release], capture_output=True)
        if archive.returncode:
            self.skipTest(f"needs a git checkout with the {release} tag")
        previous = self.root / f"previous release {release}"
        previous.mkdir()
        subprocess.run(["tar", "-x", "-C", str(previous)], input=archive.stdout, check=True)
        files = lambda root, *paths: {f.relative_to(root): f.read_bytes() for p in paths for f in
                                      ([root / p] if (root / p).is_file() else (root / p).rglob("*")) if f.is_file()}
        for runtime in ("claude", "codex"):
            for scope in ("user", "project"):
                self.runtime, self.scope = runtime, scope
                config = ((self.project / f".{runtime}") if scope == "project" else
                          Path(self.env["CLAUDE_CONFIG_DIR" if runtime == "claude" else "CODEX_HOME"]))
                shared = (config / "CLAUDE.md" if runtime == "claude" else
                          (self.project if scope == "project" else config) / "AGENTS.md")
                self.put(shared, b"# Mine\n\nKeep this.\n")
                for skill in (*SKILLS, None):
                    with self.subTest(runtime=runtime, scope=scope, skill=skill):
                        flags = ("--skill", skill) if skill else ("--all",)
                        self.install = INSTALL
                        initial = self.snapshot()
                        self.apply("install", *flags)
                        fresh = self.snapshot()
                        self.apply("remove")
                        self.install = previous / "tools/install.py"
                        self.apply("install", *flags)
                        sources = ["foundation.md", "tools/install.py",
                                   *([f"skills/{skill}"] if skill else ["skills", f"agents/{runtime}"])]
                        changed = files(previous, *sources) != files(REPO, *sources)
                        self.assertTrue(changed or skill)  # a complete installation has something to update
                        self.assertEqual(self.snapshot() != fresh, changed)
                        self.install = INSTALL
                        self.assertIn(f"Recorded selection: {skill or 'all'}", self.run_cli("status"))
                        if changed:
                            self.apply("update")
                        else:
                            self.assertIn("No changes.", self.run_cli("update"))
                        self.assertEqual(self.snapshot(), fresh)
                        self.assertIn("No changes.", self.run_cli("status"))
                        self.apply("remove")
                        self.assertEqual(self.snapshot(), initial)

    def test_legacy_checker_defers_to_installer_status_for_managed_installs(self):
        self.env["CLAUDE_CONFIG_DIR"] = str(self.home / ".claude")
        self.env["CODEX_HOME"] = str(self.home / ".codex")
        for runtime in ("claude", "codex"):
            for scope in ("user", "project"):
                self.runtime, self.scope = runtime, scope
                with self.subTest(runtime=runtime, scope=scope):
                    selection = ("--all",) if scope == "user" else ("--skill", "sensemaking")
                    self.apply("install", *selection)
                    try:
                        self.assertIn("No changes.", self.run_cli("status"))
                        before = self.snapshot()
                        proc = subprocess.run(
                            [sys.executable, "-IB", str(REPO / "tools/runtime_sync.py"), "check-install", runtime],
                            env=self.env, cwd=self.project, capture_output=True, text=True,
                        )
                        self.assertEqual(self.snapshot(), before)
                        self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
                        self.assertEqual(proc.stdout, "")
                        self.assertIn("No legacy diagnosis was made", proc.stderr)
                        self.assertIn("tools/install.py status", proc.stderr)
                        self.assertNotIn("refresh-codex", proc.stderr)
                    finally:
                        self.apply("remove")

    def test_removed_codex_refresh_leaves_user_and_managed_instructions_unchanged(self):
        config = self.home / ".codex"
        self.env["CODEX_HOME"] = str(config)
        for managed in (False, True):
            with self.subTest(managed=managed):
                self.put(config / "AGENTS.md", b"# User instructions\nKeep this.\n\n# Local conventions\nKeep this too.\n")
                if managed:
                    self.apply("install", "--all")
                before = self.snapshot()
                proc = subprocess.run(
                    [sys.executable, "-IB", str(REPO / "tools/runtime_sync.py"), "refresh-codex"],
                    env=self.env, capture_output=True, text=True,
                )
                self.assertTrue(self.snapshot() == before, "Obsolete refresh changed the installation environment")
                self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
                if managed:
                    self.assertIn("No changes.", self.run_cli("status"))

    def test_codex_preserves_existing_instructions_and_appended_edits(self):
        config = Path(self.env["CODEX_HOME"])
        md = self.put(config / "AGENTS.md", b"# User\r\nLast line without a newline")
        md.chmod(0o640)
        old = md.read_bytes()
        cfg = self.put(config / "config.toml", b'model = "example"\n')
        self.apply("install", "--skill", "sensemaking")
        self.assertTrue(md.read_bytes().endswith(old))
        later = b"\n\n## Later user edit\n"
        md.write_bytes(md.read_bytes() + later)
        self.apply("update", "--all")
        self.apply("update", "--skill", "technical-lead")
        self.assertFalse((config / "agents/finding-refuter.toml").exists())
        self.apply("remove")
        self.assertEqual(md.read_bytes(), old + later)
        self.assertEqual(md.stat().st_mode & 0o777, 0o640)
        self.assertEqual(cfg.read_bytes(), b'model = "example"\n')

    def test_claude_leaves_existing_instructions_and_settings_untouched(self):
        self.runtime = "claude"
        config = Path(self.env["CLAUDE_CONFIG_DIR"])
        md = self.put(config / "CLAUDE.md", b"# Personal instructions\n")
        settings = self.put(config / "settings.json", b'{"theme":"dark"}\n')
        before = self.snapshot()
        self.apply("install", "--all")
        self.assertEqual(md.read_bytes(), b"# Personal instructions\n")
        self.assertEqual(settings.read_bytes(), b'{"theme":"dark"}\n')
        self.apply("remove")
        self.assertEqual(self.snapshot(), before)

    def test_conflicts_stop_before_writes_and_stale_plan_fails(self):
        config = Path(self.env["CODEX_HOME"])
        plan = self.preview("install", "--all")
        md = self.put(config / "AGENTS.md", b"Recent user edit\n")
        before = self.snapshot()
        self.assertIn("Plan changed", self.run_cli("install", "--all", "--apply", plan, expected=1))
        self.assertEqual(self.snapshot(), before)
        override = self.put(config / "AGENTS.override.md", b"Active override\n")
        self.assertIn("Active override", self.run_cli("install", "--all", expected=1))
        override.unlink()
        cfg = self.put(config / "config.toml", b"[agents.finding-refuter]\n")
        self.assertIn("Role already registered", self.run_cli("install", "--all", expected=1))
        cfg.unlink()
        self.put(self.home / ".agents/skills/another/SKILL.md", b"---\nname: 'sensemaking'\n---\n")
        self.assertIn("Skill already present", self.run_cli("install", "--all", expected=1))
        self.assertEqual(md.read_bytes(), b"Recent user edit\n")

    def test_linked_path_and_legacy_foundation_refused(self):
        self.runtime = "claude"
        config = Path(self.env["CLAUDE_CONFIG_DIR"])
        md = self.put(config / "CLAUDE.md", b"@~/some/foundation.md\n")
        self.assertIn("Existing foundation", self.run_cli("install", "--all", expected=1))
        md.unlink()
        destination = config / "skills"
        destination.symlink_to(self.project, target_is_directory=True)
        self.assertIn("Symbolic link", self.run_cli("install", "--all", expected=1))
        self.assertEqual(list(self.project.iterdir()), [])

    def test_owned_edits_and_foreign_skill_entries_block_removal(self):
        self.apply("install", "--skill", "sensemaking")
        folder = self.home / ".agents/skills/sensemaking"
        extra = self.put(folder / "notes.md", b"personal")
        before = self.snapshot()
        self.assertIn("Unowned entry", self.run_cli("remove", expected=1))
        self.assertEqual(self.snapshot(), before)
        extra.unlink()
        (folder / "SKILL.md").write_bytes(b"edited")
        self.assertIn("Managed file edited", self.run_cli("remove", expected=1))
        self.assertEqual((folder / "SKILL.md").read_bytes(), b"edited")

    def test_partial_write_rolls_back_on_error(self):
        initial = self.snapshot()
        plan = self.preview("install", "--all")
        self.assertIn("injected write failure",
                      self.run_cli("install", "--all", "--apply", plan, inject="error", expected=1))
        self.assertEqual(self.snapshot(), initial)
        self.assertFalse((self.state / "pending.json").exists())

    def test_interruption_rolls_back_by_explicit_recovery(self):
        initial = self.snapshot()
        plan = self.preview("install", "--all")
        self.run_cli("install", "--all", "--apply", plan, inject="kill", expected=47)
        self.assertIn("Interrupted operation", self.run_cli("status", expected=1))
        interrupted = self.snapshot()
        self.assertNotEqual(interrupted, initial)
        recovery = self.preview("recover")
        self.assertEqual(self.snapshot(), interrupted)
        self.run_cli("recover", "--apply", recovery)
        self.assertEqual(self.snapshot(), initial)
        self.assertFalse((self.state / "pending.json").exists())

    def test_existing_empty_skill_folder_is_not_adopted(self):
        path = self.home / ".agents/skills/sensemaking"
        path.mkdir(parents=True)
        initial = self.snapshot()
        self.assertIn("Skill folder is not owned", self.run_cli("install", "--skill", "sensemaking", expected=1))
        self.assertEqual(self.snapshot(), initial)

    def test_interrupted_update_restores_shared_instructions_and_ownership(self):
        config = Path(self.env["CODEX_HOME"])
        md = self.put(config / "AGENTS.md", b"# User instructions\n")
        self.apply("install", "--skill", "sensemaking")
        initial = self.snapshot()
        manifest = next(self.state.glob("*.json"))
        old_manifest = manifest.read_bytes()
        plan = self.preview("update", "--all")
        self.run_cli("update", "--all", "--apply", plan, inject="kill", expected=47)
        self.assertNotEqual(md.read_bytes(), initial[md.relative_to(self.root)])
        self.apply("recover")
        self.assertEqual(self.snapshot(), initial)
        self.assertEqual(manifest.read_bytes(), old_manifest)
        self.assertIn("No changes.", self.run_cli("status"))

    def test_edited_managed_block_is_not_rewritten(self):
        self.apply("install", "--skill", "sensemaking")
        md = Path(self.env["CODEX_HOME"]) / "AGENTS.md"
        md.write_bytes(md.read_bytes().replace(b"Use `sensemaking`", b"Edited `sensemaking`"))
        before = self.snapshot()
        self.assertIn("missing, edited, or unowned", self.run_cli("update", expected=1))
        self.assertEqual(self.snapshot(), before)

    def test_manifest_cannot_claim_an_unselected_skill(self):
        self.apply("install", "--skill", "sensemaking")
        path = self.put(self.home / ".agents/skills/technical-lead/SKILL.md", b"unrelated skill")
        manifest = next(self.state.glob("*.json"))
        entry = json.loads(manifest.read_bytes())
        entry["files"][str(path)] = hashlib.sha256(path.read_bytes()).hexdigest()
        manifest.write_text(json.dumps(entry))
        self.assertIn("Invalid ownership", self.run_cli("remove", expected=1))

    def test_recovery_rejects_an_out_of_scope_operation(self):
        path = self.put(self.project / "unmanaged.txt", b"keep me")
        plan = self.preview("install", "--all")
        self.run_cli("install", "--all", "--apply", plan, inject="kill", expected=47)
        journal = self.state / "pending.json"
        entry = json.loads(journal.read_bytes())
        entry["ops"].insert(0, [str(path), None, {
            "bytes": base64.b64encode(path.read_bytes()).decode(), "mode": path.stat().st_mode & 0o777,
        }])
        # A checksum is not authorization. Keep the replay internally checksummed.
        target = entry["target"]
        payload = json.dumps([target, "install", entry["ops"]], sort_keys=True, separators=(",", ":")).encode()
        entry["id"] = hashlib.sha256(payload).hexdigest()[:24]
        journal.write_text(json.dumps(entry))
        self.assertIn("Invalid recovery", self.run_cli("recover", expected=1))
        self.assertEqual(path.read_bytes(), b"keep me")

    @unittest.skipUnless(sys.platform == "darwin", "macOS ACL fixture")
    def test_existing_instruction_acl_is_preserved(self):
        md = self.put(Path(self.env["CODEX_HOME"]) / "AGENTS.md", b"# User\n")
        subprocess.run(["/bin/chmod", "+a", "everyone deny execute", str(md)], check=True)
        def acl():
            return subprocess.check_output(["/bin/ls", "-le", str(md)]).splitlines()[1:]
        before = acl()
        self.assertTrue(before)
        self.assertIn("ACL", self.run_cli("install", "--all", expected=1))
        self.assertEqual(md.read_bytes(), b"# User\n")
        self.assertEqual(acl(), before)

    def test_edit_while_staging_is_preserved(self):
        md = self.put(Path(self.env["CODEX_HOME"]) / "AGENTS.md", b"# User\n")
        plan = self.preview("install", "--all")
        self.assertIn("Changed", self.run_cli("install", "--all", "--apply", plan,
                                             inject="during-stage", expected=1))
        self.assertEqual(md.read_bytes(), b"# User\nEdited during staging\n")

    def test_codex_fallback(self):
        self.scope = "project"
        config = Path(self.env["CODEX_HOME"])
        self.put(config / "config.toml", b'project_doc_fallback_filenames = ["TEAM.md"]\n')
        self.put(self.project / "TEAM.md", b"# Existing project instructions\n")
        self.assertIn("fallback", self.run_cli("install", "--all", expected=1))
        self.assertFalse((self.project / "AGENTS.md").exists())
    def test_codex_empty_override_cannot_shadow_install(self):
        self.scope = "project"
        self.put(self.project / "AGENTS.override.md", b"")
        self.assertIn("override may shadow", self.run_cli("install", "--all", expected=1))
        self.assertFalse((self.project / "AGENTS.md").exists())

    def test_codex_untrusted_project_refuses_install(self):
        self.scope = "project"
        config = Path(self.env["CODEX_HOME"])
        self.put(config / "config.toml",
                 f'[projects.{json.dumps(str(self.project))}]\ntrust_level = "untrusted"\n'.encode())
        self.assertIn("untrusted project", self.run_cli("install", "--all", expected=1))
        self.assertFalse((self.project / "AGENTS.md").exists())

    def test_codex_instruction_budget(self):
        self.scope = "project"
        initial = b"# User\n" + b"x" * 25000 + b"\nOwner instruction\n"
        md = self.put(self.project / "AGENTS.md", initial)
        self.assertIn("instruction limit", self.run_cli("install", "--all", expected=1))
        self.assertEqual(md.read_bytes(), initial)

    def test_codex_limits_check_both_project_trust_outcomes(self):
        self.scope = "project"
        config = Path(self.env["CODEX_HOME"])
        home_config = self.put(config / "config.toml", b"project_doc_max_bytes = 50000\n")
        project_config = self.put(self.project / ".codex/config.toml", b"project_doc_max_bytes = 20000\n")
        md = self.put(self.project / "AGENTS.md", b"# User\n" + b"x" * 15000)
        before = self.snapshot()
        self.assertIn("instruction limit (20000 bytes)", self.run_cli("install", "--all", expected=1))
        self.assertEqual(self.snapshot(), before)
        home_config.write_bytes(b"project_doc_max_bytes = 20000\n")
        project_config.write_bytes(b"project_doc_max_bytes = 50000\n")
        self.assertIn("instruction limit (20000 bytes)", self.run_cli("install", "--all", expected=1))
        home_config.write_bytes(b"project_doc_max_bytes = 50000\n")
        self.apply("install", "--all")
        self.assertTrue(md.read_bytes().endswith(b"x" * 15000))

    def test_recovery_rejects_directory_operation_on_managed_file(self):
        plan = self.preview("install", "--all")
        self.run_cli("install", "--all", "--apply", plan, inject="kill", expected=47)
        journal = self.state / "pending.json"
        entry = json.loads(journal.read_bytes())
        operation = next(op for op in entry["ops"] if op[0].endswith("/sensemaking/SKILL.md"))
        operation[2] = {"dir": 0o755}
        payload = json.dumps([entry["target"], "install", entry["ops"]], sort_keys=True, separators=(",", ":")).encode()
        entry["id"] = hashlib.sha256(payload).hexdigest()[:24]
        journal.write_text(json.dumps(entry))
        self.assertIn("Invalid recovery", self.run_cli("recover", expected=1))

    def test_missing_owned_directory_can_be_repaired_and_recovered(self):
        self.apply("install", "--skill", "sensemaking")
        skill = self.home / ".agents/skills/sensemaking"
        complete = self.snapshot()
        (skill / "SKILL.md").unlink()
        skill.rmdir()
        incomplete = self.snapshot()
        repair = self.preview("update")
        self.run_cli("update", "--apply", repair, inject="kill", expected=47)
        self.assertTrue(skill.is_dir())
        self.apply("recover")
        self.assertEqual(self.snapshot(), incomplete)
        self.apply("update")
        self.assertEqual(self.snapshot(), complete)
        self.assertIn("No changes.", self.run_cli("status"))

    def test_preview_rejects_journal_invalid_operations(self):
        output = self.run_cli("install", "--skill", "sensemaking", inject="invalid-plan", expected=1)
        self.assertIn("Invalid recovery record", output)
        self.assertNotIn("Plan ID", output)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_codex_ancestor_fallback_is_checked_for_duplicate_foundation(self):
        self.scope = "project"
        root = self.project
        # A discovery marker is enough for the fixture. No Git repository is initialized.
        self.put(root / ".git", b"fixture marker\n")
        cfg = Path(self.env["CODEX_HOME"])
        self.put(cfg / "config.toml", b'project_doc_fallback_filenames = ["TEAM.md"]\n')
        self.put(root / "TEAM.md", (REPO / "foundation.md").read_bytes())
        self.project = root / "subproject"
        self.project.mkdir()
        original = self.snapshot()
        result = self.run_cli("install", "--skill", "sensemaking", expected=1)
        self.assertIn("Existing foundation", result)
        self.assertIn(str(root / "TEAM.md"), result)
        self.assertNotIn("Plan ID", result)
        self.assertEqual(self.snapshot(), original)
        # Standard guidance takes precedence over that fallback at the same ancestor.
        self.put(root / "AGENTS.md", b"# Active ancestor guidance\n")
        self.apply("install", "--skill", "sensemaking")
        self.assertTrue((self.project / "AGENTS.md").exists())

    def test_recovery_refuses_later_edit(self):
        plan = self.preview("install", "--all")
        self.run_cli("install", "--all", "--apply", plan, inject="kill", expected=47)
        journal = self.state / "pending.json"
        ops = json.loads(journal.read_bytes())["ops"]
        changed = next(Path(path) for path, _, new in ops if new and "bytes" in new)
        changed.write_bytes(b"edited after interruption")
        before = self.snapshot()
        self.assertIn("Recovery would overwrite", self.run_cli("recover", expected=1))
        self.assertEqual(self.snapshot(), before)
        self.assertTrue(journal.exists())


if __name__ == "__main__":
    unittest.main()
