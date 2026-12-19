"""Runtime wrappers for the neutral role definitions, and a read-only check for legacy linked installs.

Usage: python3 -I tools/runtime_sync.py <command>
  render         write agents/claude/*.md and agents/codex/*.toml from roles/*.md
  check          exit 1 if a generated wrapper differs from what roles/ produces
  check-install [claude|codex ...]
                 exit 1 if a legacy linked install differs from the expected layout;
                 exit 2 without a diagnosis if installer records are present;
                 checks both runtimes unless given the ones installed here (a Claude-only machine: check-install claude)

For current installations, see docs/installation.md and docs/manual-integration.md.

roles/<name>.md holds the definition: frontmatter (name, description, skills) and a body with two slots, each on its
own line or at the start of a paragraph: {{skills}} (how the runtime loads the role's skills) and {{capabilities}}
(what the role can and can't do there). Everything else is shared by every runtime. External controllers can fill the same
slots through their adapters.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = ["sensemaking", "natural-technical-language", "system-integrity", "technical-lead"]

READ_ONLY = {
    "claude": "You can only read and search files. You can't run commands, edit, commit, push, deploy, post, message "
              "anyone or start other agents; don't ask to.",
    "codex": "Read only. Inspect files and use read-only commands (for example git status, git diff, git log, test "
             "listings); never edit, create or delete files, commit, push, deploy, post, message anyone, change "
             "configuration, or spawn other agents. If the sandbox would allow a write, still do not write.",
}
SKILL_LINES = {
    ("claude", "system-integrity-reviewer"): "Review the target you're given using the preloaded `system-integrity` "
                                             "skill, in review mode.",
    ("claude", "finding-refuter"): "",
    ("codex", "system-integrity-reviewer"): "Review the target you're given using the `$system-integrity` skill, in "
                                            "review mode. Read its SKILL.md first if it is not already loaded.",
    ("codex", "finding-refuter"): "Use the `$system-integrity` skill. Read its SKILL.md first if it is not already "
                                  "loaded.",
}
CODEX_HEADER = """# Generated from roles/{name}.md by tools/runtime_sync.py; edit the role there, not here.
# Codex custom agent role (discovered from ~/.codex/agents/**/*.toml, or declared in ~/.codex/config.toml).
# A spawned role inherits the parent session's sandbox, approval policy and cwd; a role file cannot make it
# read-only. Codex's own sandbox doesn't guarantee it either: an execpolicy `allow` rule in CODEX_HOME/rules runs a
# matching command outside the sandbox, even under `-s read-only` and `--ignore-user-config` (seen 2026-12-12 on
# 0.177.1). Read-only here is by instruction; an enforced boundary has to come from outside the runtime.
"""
CODEX_FEATURES = """
# Enforced by Codex for the spawned role (a role layer may only disable these): no app connectors or plugins
# (no external communication through them), no persistent memory, no permission-escalation requests.
[features]
apps = false
plugins = false
memories = false
request_permissions_tool = false
"""
_NOTE = (" Read-only by instruction only: Codex's sandbox doesn't enforce it for commands that match an execpolicy "
         "allow rule.")
CODEX_NOTE = {"system-integrity-reviewer": _NOTE, "finding-refuter": _NOTE}
NICKNAMES = {"system-integrity-reviewer": "Integrity", "finding-refuter": "Refuter"}
WRAPPERS = [("claude", "system-integrity-reviewer"), ("claude", "finding-refuter"),
            ("codex", "system-integrity-reviewer"), ("codex", "finding-refuter")]


def load_role(name: str) -> tuple[dict, str]:
    text = (REPO / "roles" / f"{name}.md").read_text()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        v = v.strip()
        meta[k.strip()] = [s.strip() for s in v.strip("[]").split(",") if s.strip()] if v.startswith("[") else v
    return meta, text[m.end():]


def fill(body: str, skills: str, capabilities: str) -> str:
    """The body with both slots filled. An empty slot on its own line disappears with its paragraph break."""
    body = re.sub(r"(?m)^\{\{skills\}\}\n\n", (skills + "\n\n") if skills else "", body)
    body = body.replace("{{capabilities}}", capabilities)
    if "{{" in body:
        raise SystemExit(f"unfilled slot in role body: {re.findall(r'{{[^}]*}}', body)}")
    return body.strip() + "\n"


def render(runtime: str, name: str) -> tuple[Path, str]:
    meta, body = load_role(name)
    text = fill(body, SKILL_LINES[(runtime, name)], READ_ONLY[runtime])
    if runtime == "claude":
        skills = "".join(f"\n  - {s}" for s in meta.get("skills", []))
        out = (f"---\nname: {meta['name']}\ndescription: {meta['description']}\ntools: Read, Grep, Glob\n"
               f"skills:{skills}\n---\n\n{text}")
        return REPO / "agents" / "claude" / f"{name}.md", out
    desc = meta["description"].replace("Use only when the user", "Spawn only when the user")
    desc = desc.replace(". Brief it", "." + CODEX_NOTE[name] + " Brief it", 1)
    out = (CODEX_HEADER.format(name=name) + f'name = "{meta["name"]}"\ndescription = {json.dumps(desc)}\n'
           f'nickname_candidates = ["{NICKNAMES[name]}"]\ndeveloper_instructions = """\n{text}"""\n' + CODEX_FEATURES)
    return REPO / "agents" / "codex" / f"{name}.toml", out


def check() -> list[str]:
    problems = []
    for rt, name in WRAPPERS:
        path, text = render(rt, name)
        if not path.exists() or path.read_text() != text:
            problems.append(f"{path.relative_to(REPO)} differs from roles/{name}.md (run: tools/runtime_sync.py render)")
    return problems


def split_codex_agents(text: str) -> tuple[str, str]:
    """~/.codex/AGENTS.md is the foundation followed by the machine's own section, which starts at the second
    top-level heading (the foundation has exactly one)."""
    heads = [m.start() for m in re.finditer(r"(?m)^# ", text)]
    if len(heads) < 2:
        return text, ""
    return text[:heads[1]], text[heads[1]:]


RUNTIMES = ("claude", "codex")


class LegacyCheckNotApplicable(Exception):
    """Installer records take precedence over a check for the historical layout."""


def check_install(home: Path = Path.home(), runtimes: tuple[str, ...] = RUNTIMES) -> list[str]:
    unknown = set(runtimes) - set(RUNTIMES)
    if unknown or not runtimes:
        raise ValueError(f"runtimes must be among {RUNTIMES}, got {runtimes}")
    state = home / ".engineering-sense"
    if any(state.glob("*.json")) or (state / ".journal.tmp").exists():
        raise LegacyCheckNotApplicable(
            "Installer records are present. No legacy diagnosis was made. "
            "For an installer-managed target, run python3 -I tools/install.py status "
            "with its original --runtime and --scope, and --project for project scope. "
            "Use the same CODEX_HOME or CLAUDE_CONFIG_DIR if customized. "
            "See docs/installation.md."
        )
    problems = []
    foundation = (REPO / "foundation.md").read_text()
    if foundation.count("\n# ") + foundation.startswith("# ") != 1:
        problems.append("foundation.md must have exactly one top-level heading for the legacy Codex check")
    if "claude" in runtimes:
        problems += _check_claude(home)
    if "codex" in runtimes:
        problems += _check_codex(home, foundation)
    return problems + check()


def _links_to(p: Path, target: Path) -> bool:
    """A symlink resolving to target, however it is written (relative, or through a linked folder)."""
    return p.is_symlink() and p.resolve() == target.resolve()


def _imports_foundation(claude_md: Path, home: Path) -> bool:
    """CLAUDE.md has an @-import line that resolves to this repository's foundation.md (absolute or ~/)."""
    want = (REPO / "foundation.md").resolve()
    for line in claude_md.read_text().splitlines():
        line = line.strip()
        if line.startswith("@"):
            ref = line[1:].split()[0] if line[1:].strip() else ""
            if ref.startswith("~/"):
                ref = str(home / ref[2:])
            if ref.startswith("/") and Path(ref).resolve() == want:
                return True
    return False


def _skill_links(base: Path) -> list[str]:
    problems = []
    for s in SKILLS:
        p = base / s
        if not _links_to(p, REPO / "skills" / s):
            problems.append(f"{p} doesn't link to {REPO / 'skills' / s}")
    return problems


def _check_claude(home: Path) -> list[str]:
    problems = []
    claude_md = home / ".claude" / "CLAUDE.md"
    if not claude_md.exists() or not _imports_foundation(claude_md, home):
        problems.append(f"{claude_md} doesn't import {REPO / 'foundation.md'}")
    problems += _skill_links(home / ".claude" / "skills")
    for name in ("system-integrity-reviewer", "finding-refuter"):
        p = home / ".claude" / "agents" / f"{name}.md"
        if not _links_to(p, REPO / "agents" / "claude" / f"{name}.md"):
            problems.append(f"{p} doesn't link to agents/claude/{name}.md")
    return problems


def _check_codex(home: Path, foundation: str) -> list[str]:
    problems = _skill_links(home / ".codex" / "skills")
    codex_md = home / ".codex" / "AGENTS.md"
    if not codex_md.exists():
        problems.append(f"{codex_md} is missing")
    else:
        head, tail = split_codex_agents(codex_md.read_text())
        if head != foundation and head.rstrip("\n") != foundation.rstrip("\n"):
            problems.append(f"{codex_md}: the legacy foundation part differs from foundation.md; "
                            "see docs/installation.md or docs/manual-integration.md")
        if not tail:
            problems.append(f"{codex_md}: no routing section after the foundation")
    cfg = home / ".codex" / "config.toml"
    cfg_text = cfg.read_text() if cfg.exists() else ""
    for name in ("system-integrity-reviewer", "finding-refuter"):
        want = str(REPO / "agents" / "codex" / f"{name}.toml")
        if f"[agents.{name}]" not in cfg_text or want not in cfg_text:
            problems.append(f"{cfg} doesn't declare [agents.{name}] with config_file = {want}")
    return problems


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "render":
        for rt, name in WRAPPERS:
            path, text = render(rt, name)
            path.write_text(text)
            print("wrote", path.relative_to(REPO))
    elif cmd in ("check", "check-install"):
        try:
            problems = check() if cmd == "check" else check_install(runtimes=tuple(sys.argv[2:]) or RUNTIMES)
        except LegacyCheckNotApplicable as e:
            print(e, file=sys.stderr)
            sys.exit(2)
        except ValueError as e:
            raise SystemExit(str(e))
        print("\n".join(problems) or "ok")
        sys.exit(1 if problems else 0)
    else:
        print(__doc__)
        sys.exit(2)
