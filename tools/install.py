"""Install Engineering Sense & Judgement from a local release (Python 3.11+, POSIX)."""
from __future__ import annotations

import argparse
import base64
from contextlib import contextmanager
import ctypes
import errno
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import tomllib

sys.dont_write_bytecode = True  # A preview must not write into the release.
REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
import runtime_sync
SKILLS = tuple(runtime_sync.SKILLS)
ROLES = ("system-integrity-reviewer", "finding-refuter")
BEGIN = b"<!-- engineering-sense:begin -->"
END = b"<!-- engineering-sense:end -->"


class Conflict(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Conflict(str(message))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def blob(data, mode=0o644):
    return {"bytes": base64.b64encode(data).decode(), "mode": mode}


def contents(item):
    return base64.b64decode(item["bytes"], validate=True)


def checked(path):
    for part in reversed((*path.parents, path)):
        require(not part.is_symlink(), f"Symbolic link at {part}; resolve it manually.")
    return path


def snapshot(path):
    checked(path)
    try:
        mode = path.stat().st_mode
    except FileNotFoundError:
        return None
    if stat.S_ISDIR(mode):
        return {"dir": stat.S_IMODE(mode)}
    require(stat.S_ISREG(mode), f"Unsupported file at {path}")
    # Replacing a hard-linked file would break a relationship outside this install.
    require(path.stat().st_nlink == 1, f"Hard-linked file at {path}")
    return blob(path.read_bytes(), stat.S_IMODE(mode))


def read(path):
    item = snapshot(path)
    require(item is None or "bytes" in item, f"Expected a file at {path}")
    return contents(item) if item else b""


def fsync_dir(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def instruction_group(path):
    """Refuse shared instruction files whose access controls we cannot reproduce."""
    message = f"Cannot preserve access metadata at {path}; use manual integration."
    metadata = path.stat()
    require(metadata.st_uid == os.getuid() and not getattr(metadata, "st_flags", 0), message)
    if sys.platform == "darwin":
        libc = ctypes.CDLL(None, use_errno=True)
        libc.acl_get_file.argtypes = [ctypes.c_char_p, ctypes.c_int]
        libc.acl_get_file.restype = ctypes.c_void_p
        libc.acl_free.argtypes = [ctypes.c_void_p]
        acl = libc.acl_get_file(os.fsencode(path), 0x100)  # ACL_TYPE_EXTENDED
        if acl:
            libc.acl_free(acl)
            raise Conflict(f"Existing or inherited ACL at {path}; use manual integration.")
        require(ctypes.get_errno() == errno.ENOENT, f"Cannot establish ACL status: {message}")
        libc.listxattr.argtypes = [ctypes.c_char_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int]
        libc.listxattr.restype = ctypes.c_ssize_t
        name = os.fsencode(path)
        size = libc.listxattr(name, None, 0, 1)  # XATTR_NOFOLLOW
        require(size >= 0, message)
        if size:
            buffer = ctypes.create_string_buffer(size)
            used = libc.listxattr(name, buffer, size, 1)
            require(used == size and set(buffer.raw.split(b"\0")) <= {b"", b"com.apple.provenance"}, message)
    elif sys.platform == "linux":
        # Decline files with extended metadata rather than losing ACLs or security labels.
        require(not os.listxattr(path, follow_symlinks=False), f"ACL or extended attributes: {message}")
    else:
        raise Conflict(message)
    return metadata.st_gid


def operation_snapshot(path, old, new):
    entry = snapshot(path)
    if entry and "bytes" in entry and any(item and "gid" in item for item in (old, new)):
        entry["gid"] = instruction_group(path)
    return entry


def atomic_file(path, item, scratch, old=None):
    checked(path)
    with scratch.open("xb") as file:
        group = item.get("gid")
        if group is not None and os.fstat(file.fileno()).st_gid != group:
            os.fchown(file.fileno(), -1, group)
        os.fchmod(file.fileno(), item["mode"])
        file.write(contents(item))
        file.flush()
        os.fsync(file.fileno())
    if "gid" in item:
        require(instruction_group(scratch) == item["gid"], f"Could not preserve file group: {path}")
    require(operation_snapshot(path, old, item) == old, f"Changed while staging replacement: {path}")
    os.replace(scratch, path)


def set_path(path, old, new, scratch):
    require(operation_snapshot(path, old, new) == old, f"Changed since preview: {path}")
    if new is None:
        if "dir" in old:
            path.rmdir()
        else:
            path.unlink()
    elif "dir" in new:
        path.mkdir(mode=new["dir"])
    else:
        atomic_file(path, new, scratch, old)
    fsync_dir(path.parent)


def check_state(state):
    checked(state)
    if not state.exists():
        return
    metadata = state.stat()
    require(stat.S_ISDIR(metadata.st_mode) and metadata.st_uid == os.getuid()
            and not stat.S_IMODE(metadata.st_mode) & 0o077, f"State directory must be private: {state}")


@contextmanager
def locked(state):
    check_state(state)
    state.mkdir(mode=0o700, exist_ok=True)
    check_state(state)
    fd = os.open(state, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise Conflict("Another installation operation is running.") from exc
        yield
    finally:
        os.close(fd)


def markdown_name(data):
    if not data.startswith(b"---"):
        return None
    parts = re.split(rb"(?m)^---[ \t]*\r?$", data, maxsplit=2)
    if len(parts) != 3:
        return None
    name = re.search(rb"""(?m)^name:[ \t]*['"]?([\w-]+)""", parts[1])
    return name[1].decode() if name else None


def routing(selected, agents):
    lines = []
    if "sensemaking" in selected:
        lines.append("Use `sensemaking` to establish what evidence supports in supplied material.")
    if "natural-technical-language" in selected:
        lines.append("Use `natural-technical-language` to compose or edit understood content for its reader, including drafts on the user's behalf. Apply a style profile only when explicitly selected.")
    else:
        lines.append("Natural Technical Language is not included in this selection. Apply the foundation's drafting and authority rules without assuming the skill is available.")
    if "technical-lead" in selected:
        lines.append("Use `technical-lead` for consequential technical choices and recommendations. Keep routine choices brief and preserve the decision owner's authority.")
    if "system-integrity" in selected:
        lines.append("Use `system-integrity` when reviewing work or choosing between proposed fixes, diagnosing failures, changing shared things (your own implementation included, however small the diff) or deciding whether a change is safe to proceed.")
    if agents:
        lines.append("Use `system-integrity-reviewer` or `finding-refuter` on explicit request. Also use the reviewer when correcting a demonstrated defect that something relies on, as System Integrity describes, and for the one independent examination before acceptance that the chosen execution approach (Standard, or a project's policy) calls for, unless a qualifying independent examination of the same state against the same requirement is already part of the work.")
    else:
        lines.append("This selection installs no review agents. If independent examination is needed, use an available independent examiner or say what remains unverified.")
    return ("\n\n## Engineering Sense skill routing\n\n" + "\n".join(f"- {line}" for line in lines) + "\n").encode()


def block(data):
    if BEGIN not in data and END not in data:
        return b""
    require(data.count(BEGIN) == data.count(END) == 1, "Duplicate or malformed foundation markers.")
    match = re.search(rb"(?ms)^" + re.escape(BEGIN) + rb"\n.*?^" + re.escape(END) + rb"\n\n", data)
    require(match is not None, "Malformed foundation block.")
    return match[0]


def require_no_foundation(data, path):
    require(BEGIN not in data and b"# Working foundation" not in data
            and not re.search(rb"(?m)^\s*@.*foundation\.md\b", data),
            f"Existing foundation in {path}; reconcile it manually before installing.")


class Target:
    def __init__(self, args):
        home = Path.home().resolve()
        self.runtime = args.runtime
        self.project = Path(args.project).resolve(strict=True) if args.project else None
        require(not self.project or self.project.is_dir(), "Project must be a directory.")
        user_config = Path(os.environ.get(
            "CLAUDE_CONFIG_DIR" if self.runtime == "claude" else "CODEX_HOME",
            home / (".claude" if self.runtime == "claude" else ".codex"),
        )).expanduser().resolve()
        self.user_config = user_config
        self.config = self.project / (".claude" if self.runtime == "claude" else ".codex") if self.project else user_config
        self.user_skills = user_config / "skills" if self.runtime == "claude" else home / ".agents/skills"
        self.skills = (self.config / "skills" if self.runtime == "claude" else self.project / ".agents/skills") if self.project else self.user_skills
        self.agents = self.config / "agents"
        self.instructions = (self.config / "rules/engineering-sense.md" if self.runtime == "claude"
                             else (self.project or self.config) / "AGENTS.md")
        self.state = home / ".engineering-sense"
        require(not self.config.is_relative_to(self.state) and not self.skills.is_relative_to(self.state),
                "Installation destinations overlap installer state.")
        require(not self.config.is_relative_to(REPO) and not self.skills.is_relative_to(REPO)
                and not self.instructions.is_relative_to(REPO), "Choose a destination outside the release source.")
        self.protected_roots = {home, self.project, Path(self.config.anchor), REPO, self.state}
        self.identity = [self.runtime, args.scope, str(self.project), str(self.config), str(self.skills)]
        self.key = digest(encode(self.identity))[:24]
        self.manifest = self.state / f"{self.key}.json"

    def payload(self, selection):
        problems = runtime_sync.check()
        require(not problems, "\n".join(problems))
        result = {}
        selected = SKILLS if selection == "all" else (selection,)
        for name in selected:
            folder = REPO / "skills" / name
            paths = sorted(folder.rglob("*"))
            require((folder / "SKILL.md").is_file(), f"Missing skill {name}")
            for path in paths:
                checked(path)
                if path.is_file():
                    result[self.skills / name / path.relative_to(folder)] = read(path)
        if selection == "all":
            extension = ".md" if self.runtime == "claude" else ".toml"
            for name in ROLES:
                path = Path(name + extension)
                result[self.agents / path] = read(REPO / "agents" / self.runtime / path)
        foundation = read(REPO / "foundation.md").rstrip(b"\n") + routing(selected, selection == "all")
        return result, foundation

    def project_roots(self):
        if not self.project:
            return []
        chain = (self.project, *self.project.parents)
        root = next((path for path in chain if (path / ".git").exists()), self.project)
        return list(reversed(chain[:chain.index(root) + 1]))

    def check_codex_instructions(self, replacement, unmanaged):
        """Check each possible effective instruction chain for the selected scope."""
        override = self.instructions.with_name("AGENTS.override.md")
        require(snapshot(override) is None, f"Active override may shadow the destination: {override}")
        system = Path("/etc/codex").resolve()
        configs = (system, self.user_config)
        options = {}
        roots = self.project_roots()
        settings = ("model_instructions_file", "experimental_instructions_file", "project_root_markers", "profile")

        def load_config(directory):
            require(not read(directory / "requirements.toml"),
                    f"Cannot establish managed Codex instruction loading at {directory}; use manual integration.")
            config = tomllib.loads(read(directory / "config.toml").decode("utf-8"))
            projects = config.get("projects", {})
            require(isinstance(projects, dict) and all(isinstance(item, dict) for item in projects.values()),
                    "Cannot establish Codex project trust; use manual integration.")
            if self.project:
                for path, item in projects.items():
                    if item.get("trust_level") == "untrusted":
                        trust_path = Path(path).expanduser()
                        require(trust_path.is_absolute() and not self.project.is_relative_to(trust_path.resolve()),
                                f"Codex may skip instructions in an untrusted project: {path}; use manual integration.")
            return config

        for config in configs:
            options.update(load_config(config))
        require(not os.environ.get("CODEX_PROFILE")
                and not list(checked(self.user_config).glob("*.config.toml")),
                "Cannot establish Codex profile instruction loading; use manual integration.")
        # Project settings depend on trust. Check both the base and merged cases.
        merged = dict(options)
        for root in roots:
            merged.update(load_config(root / ".codex"))
        for config in (options, merged):
            require(not config.get("profiles") and not any(key in config for key in settings),
                    "Cannot establish custom Codex instruction discovery; use manual integration.")
            limit = config.get("project_doc_max_bytes", 32 * 1024)
            fallbacks = config.get("project_doc_fallback_filenames", [])
            require(type(limit) is int and limit > 0 and isinstance(fallbacks, list)
                    and all(isinstance(name, str) and name not in ("", ".", "..")
                            and Path(name).name == name for name in fallbacks),
                    "Cannot establish Codex instruction limit or fallback filenames; use manual integration.")

            def documents(root, names):
                for name in names:
                    path = root / name
                    data = read(path)
                    if data.strip():
                        return path, data
                return None, b""

            chain = []
            for root in (self.user_config, *roots):
                names = ["AGENTS.override.md", "AGENTS.md"]
                if root in roots:
                    names += fallbacks
                current_path, current = documents(root, names)
                if root == self.instructions.parent:
                    require(current_path in (None, self.instructions),
                            f"Installation would hide active Codex override or fallback {current_path}; use manual integration.")
                    chain.append((self.instructions, replacement))
                elif current_path is not None:
                    chain.append((current_path, current))
            require(sum(path == self.instructions for path, _ in chain) == 1,
                    "Codex would load the installation destination more than once; use manual integration.")
            for path, data in chain:
                require_no_foundation(unmanaged if path == self.instructions else data, path)
            total = sum(len(data) for _, data in chain) + 2 * max(0, len(chain) - 1)
            require(total <= limit, f"Codex instruction limit ({limit} bytes) could truncate existing guidance; use manual integration.")

    def detect_conflicts(self, selection, owned):
        skill_names = set(SKILLS if selection == "all" else (selection,))
        role_names = set(ROLES if selection == "all" else ())
        configs = {self.config, self.user_config}
        skills = {self.skills, self.user_skills}
        instruction_roots = {self.project or self.config, self.user_config}
        for path in self.project_roots():
            configs.add(path / (".claude" if self.runtime == "claude" else ".codex"))
            skills.add(path / (".claude/skills" if self.runtime == "claude" else ".agents/skills"))
            instruction_roots.add(path)
        if self.runtime == "codex":
            skills.add(self.user_config / "skills")  # Earlier checkout-linked setup.
        for folder in sorted(skills):
            checked(folder)
            for path in sorted(folder.glob("*/SKILL.md")):
                if path in owned:
                    continue
                require(not (path.parent.name in skill_names or markdown_name(read(path)) in skill_names),
                        f"Skill already present at {path}; remove the duplicate manually.")
        extension = "*.md" if self.runtime == "claude" else "*.toml"
        for config in sorted(configs):
            if self.runtime == "codex" and role_names:
                text = read(config / "config.toml")
                roles = tomllib.loads(text.decode("utf-8")).get("agents", {}) if text else {}
                require(isinstance(roles, dict), f"Invalid agents table in {config / 'config.toml'}")
                require(not role_names.intersection(roles), f"Role already registered in {config / 'config.toml'}")
            if role_names:
                directory = checked(config / "agents")
                for path in sorted(directory.rglob(extension)):
                    if path in owned:
                        continue
                    data = read(path)
                    name = markdown_name(data) if self.runtime == "claude" else tomllib.loads(data.decode("utf-8")).get("name")
                    require(path.stem not in role_names and name not in role_names, f"Role already present at {path}")
        if self.runtime == "codex":
            return  # Codex uses the effective instruction chain, including configured fallbacks.
        paths = {path for config in configs for path in (
            config / "CLAUDE.md", config / "CLAUDE.local.md",
            *checked(config / "rules").rglob("*.md"))}
        if self.project:
            paths.update(p / name for p in instruction_roots - {self.user_config}
                         for name in ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md"))
        for path in sorted(paths - owned):
            require_no_foundation(read(path), path)

    def allows_file(self, path, selection):
        selected = SKILLS if selection == "all" else (selection,)
        return ((self.runtime == "claude" and path == self.instructions) or
                (selection == "all" and path.parent == self.agents and path.stem in ROLES
                 and path.suffix == (".md" if self.runtime == "claude" else ".toml"))
                or any(path != self.skills / name and path.is_relative_to(self.skills / name) for name in selected))

    def allows_directory(self, path):
        return (path in (self.config, self.agents, self.skills.parent, self.instructions.parent)
                or path.is_relative_to(self.skills)) and path not in self.protected_roots

    def manifest_data(self, raw):
        if not raw:
            return {"selection": None, "files": {}, "dirs": [], "block": None}
        data = json.loads(raw)
        message = "Invalid ownership manifest; reconcile manually."
        require(isinstance(data, dict) and data.get("target") == self.identity, message)
        selected = data.get("selection")
        require(selected in (*SKILLS, "all"), message)
        files, dirs = data.get("files"), data.get("dirs")
        require(isinstance(files, dict) and isinstance(dirs, list), message)
        require(all(valid_path(p) and self.allows_file(Path(p), selected) and valid_hash(h)
                    for p, h in files.items()), message)
        expected = {self.skills / name / "SKILL.md" for name in (SKILLS if selected == "all" else (selected,))}
        if self.runtime == "claude":
            expected.add(self.instructions)
            require(data.get("block") is None and data.get("instruction_created") is False, message)
        else:
            require(valid_hash(data.get("block")) and type(data.get("instruction_created")) is bool, message)
        if selected == "all":
            extension = ".md" if self.runtime == "claude" else ".toml"
            expected.update(self.agents / (name + extension) for name in ROLES)
        require(all(str(path) in files for path in expected), message)
        parents = {str(parent) for path in [*map(Path, files), self.instructions] for parent in path.parents}
        require(all(valid_path(path) and path in parents and self.allows_directory(Path(path))
                    for path in dirs), message)
        require(len(dirs) == len(set(dirs)), message)
        return data


def valid_path(value):
    return (isinstance(value, str) and Path(value).is_absolute()
            and ".." not in Path(value).parts and str(Path(value)) == value)


def valid_hash(value):
    return isinstance(value, str) and re.fullmatch(r"[a-f0-9]{64}", value) is not None


def file_entry(entry):
    if entry is None:
        return b""
    require(isinstance(entry, dict) and isinstance(entry.get("bytes"), str)
            and set(entry) <= {"bytes", "mode", "gid"} and type(entry.get("mode")) is int
            and 0 <= entry["mode"] <= 0o777 and ("gid" not in entry or
            (type(entry["gid"]) is int and entry["gid"] >= 0)), "Invalid recovery file entry.")
    return contents(entry)


def checked_journal(target, data):
    error = "Invalid recovery record; reconcile manually."
    require(isinstance(data, dict) and data.get("target") == target.identity,
            "Pending operation is for a different runtime or scope.")
    action, ops, tag = data.get("action"), data.get("ops"), data.get("id")
    require(action in ("install", "update", "remove") and isinstance(ops, list) and ops
            and tag == digest(encode([target.identity, action, ops]))[:24], error)
    before = target.manifest_data(file_entry(data.get("before")))
    after = target.manifest_data(file_entry(data.get("after")))
    require((action == "install" and after["selection"] and before["selection"] in (None, after["selection"]))
            or (action == "update" and before["selection"] and after["selection"])
            or (action == "remove" and before["selection"] and not after["selection"]), error)
    seen = set()
    for entry in ops:
        require(isinstance(entry, list) and len(entry) == 3, error)
        path, old, new = entry
        require(valid_path(path) and path not in seen and old != new, error)
        seen.add(path)
        if path == str(target.manifest):
            require(entry == ops[-1] and [old, new] == [data["before"], data["after"]], error)
        elif any(isinstance(item, dict) and "dir" in item for item in (old, new)):
            require((old is None and path in after["dirs"] and
                     type(new.get("dir")) is int and 0 <= new["dir"] <= 0o755)
                    or (new is None and path in before["dirs"] and path not in after["dirs"] and
                        type(old.get("dir")) is int and 0 <= old["dir"] <= 0o777), error)
            require(set(old or new) == {"dir"}, error)
        elif target.runtime == "codex" and path == str(target.instructions):
            old_data, new_data = file_entry(old), file_entry(new)
            old_block, new_block = block(old_data), block(new_data)
            require((digest(old_block) if old_block else None) == before["block"]
                    and (digest(new_block) if new_block else None) == after["block"]
                    and (old_data.replace(old_block, b"", 1) if old_block else old_data)
                    == (new_data.replace(new_block, b"", 1) if new_block else new_data), error)
            require((old is not None or after.get("instruction_created"))
                    and (new is not None or before.get("instruction_created")), error)
            if old is not None:
                require("gid" in old, error)
                if new is not None:
                    require((old["mode"], old["gid"]) == (new["mode"], new.get("gid")), error)
            else:
                require(new is not None and "gid" not in new, error)
        else:
            require(path in before["files"] or path in after["files"], error)
            require((old is None or digest(file_entry(old)) == before["files"].get(path))
                    and (digest(file_entry(new)) if new else None) == after["files"].get(path), error)
    require((data["before"] != data["after"]) == (str(target.manifest) in seen), error)
    current_manifest = snapshot(target.manifest)
    require(current_manifest in (data["before"], data["after"]), error)
    return ops, tag


def make_plan(target, action, requested):
    saved = read(target.manifest)
    prior = target.manifest_data(saved)
    selection = requested or prior["selection"]
    if action == "install" and prior["selection"] and prior["selection"] != selection:
        raise Conflict("Use update to change an existing selection.")
    require(action not in ("update", "remove") or prior["selection"], "No managed installation at this scope.")
    if action == "remove":
        selection = None
    payload, foundation = target.payload(selection) if selection else ({}, b"")
    previous = {Path(p): h for p, h in prior["files"].items()}
    old_dirs = {Path(path) for path in prior["dirs"]}
    for name in SKILLS:
        folder = target.skills / name
        tracked = {p for p in previous if p.is_relative_to(folder)}
        present = checked(folder).exists() if tracked or (selection in ("all", name)) else False
        if present and not tracked:
            raise Conflict(f"Skill folder is not owned: {folder}")
        if tracked and present:
            for path in folder.rglob("*"):
                require(path in tracked or path in old_dirs, f"Unowned entry in managed skill: {path}")
    if selection:
        target.detect_conflicts(selection, set(previous) | ({target.instructions} if prior["block"] else set()))
    changes = {}
    new_hashes = {}

    def add(path, old, new):
        if old != new:
            changes[path] = (old, new)

    if target.runtime == "claude" and selection:
        payload[target.instructions] = foundation
    for path in sorted(set(previous) | payload.keys()):
        old = snapshot(path)
        if path in previous:
            require(old is None or ("bytes" in old and digest(contents(old)) == previous[path]),
                    f"Managed file edited: {path}")
        else:
            require(old is None, f"Path already exists and is not owned: {path}")
        if path in payload:
            data = payload[path]
            new_hashes[str(path)] = digest(data)
            add(path, old, blob(data, old["mode"] if old else 0o644))
        else:
            add(path, old, None)
    if target.runtime == "codex" and (selection or prior["block"]):
        old = snapshot(target.instructions)
        data = read(target.instructions)
        managed = block(data)
        require(not data.startswith(b"\xef\xbb\xbf"), "Merge the foundation manually into this BOM-prefixed file.")
        expectation = prior["block"]
        require(digest(managed) == expectation if expectation else not managed,
                f"Foundation block is missing, edited, or unowned in {target.instructions}")
        inserted = BEGIN + b"\n" + foundation + END + b"\n\n" if selection else b""
        unmanaged = data.replace(managed, b"", 1) if managed else data
        new = data.replace(managed, inserted, 1) if managed else inserted + data
        if selection:
            target.check_codex_instructions(new, unmanaged)
        created = prior.get("instruction_created", old is None)
        replacement = blob(new, old["mode"] if old else 0o644) if new or not created else None
        if old is not None and old != replacement:
            old["gid"] = instruction_group(target.instructions)
            if replacement is not None:
                replacement["gid"] = old["gid"]
        add(target.instructions, old, replacement)
    else:
        inserted, created = b"", False

    needed = set()
    for path in payload.keys() | ({target.instructions} if inserted else set()):
        for parent in path.parents:
            item = snapshot(parent)
            if item is None:
                needed.add(parent)
            else:
                require("dir" in item, f"Expected a directory at {parent}")
    mask = os.umask(0)
    os.umask(mask)
    require(all(target.allows_directory(path) for path in needed),
            "An enclosing directory is missing outside the installation layout.")
    for path in needed:
        add(path, None, {"dir": 0o755 & ~mask})
    for path in sorted(old_dirs - needed, key=lambda p: (-len(p.parts), str(p))):
        item = snapshot(path)
        if item and "dir" in item and not any(
            child not in changes or changes[child][1] is not None for child in path.iterdir()
        ) and not any(p.is_relative_to(path) and new is not None for p, (_, new) in changes.items()):
            add(path, item, None)
    owned_dirs = (old_dirs | needed) - {p for p, (_, new) in changes.items() if new is None}
    active_parents = {parent for path in [*payload, target.instructions] for parent in path.parents}
    new_manifest = {"target": target.identity, "selection": selection, "files": new_hashes,
                    "dirs": sorted(map(str, owned_dirs & active_parents)),
                    "block": digest(inserted) if inserted else None, "instruction_created": created}
    # Create parents first, remove children before parents, and commit ownership last.
    ops = sorted(changes.items(), key=lambda entry: (entry[1][1] is None,
                len(entry[0].parts) if entry[1][1] is not None else -len(entry[0].parts), str(entry[0])))
    old = snapshot(target.manifest)
    new = blob(encode(new_manifest), 0o600) if selection else None
    if old != new:
        ops.append((target.manifest, (old, new)))
    return [[str(p), old, new] for p, (old, new) in ops]


def show(ops, plan_id):
    for path, old, new in ops:
        print(f"{'remove' if new is None else 'create' if old is None else 'update':6} {path}")
    print(f"Plan ID: {plan_id}" if ops else "No changes.")


def transaction_record(target, action, ops, plan_id):
    manifest = snapshot(target.manifest)
    before, after = next(((old, new) for path, old, new in ops if Path(path) == target.manifest),
                         (manifest, manifest))
    record = {"id": plan_id, "action": action, "target": target.identity, "ops": ops,
              "before": before, "after": after}
    checked_journal(target, record)
    return record


def transact(target, journal, record):
    state = target.state
    ops, plan_id = checked_journal(target, record)
    for index, (path, _, _) in enumerate(ops):
        require(snapshot(scratch_path(Path(path), plan_id, index)) is None, f"Transaction scratch path already exists for {path}")
    scratch = state / ".journal.tmp"
    require(not checked(scratch).exists(), f"Unfinished journal preparation at {scratch}; inspect it before retrying.")
    atomic_file(journal, blob(encode(record), 0o600), scratch)
    fsync_dir(state)
    try:
        for index, (path, old, new) in enumerate(ops):
            p = Path(path)
            set_path(p, old, new, scratch_path(p, plan_id, index))
    except (OSError, Conflict, KeyboardInterrupt) as error:
        try:
            rollback(target, journal, preview=True, display=False)
            rollback(target, journal)
        except (OSError, Conflict) as recovery:
            raise Conflict(f"{error}; rollback stopped: {recovery}") from error
        raise
    journal.unlink()
    fsync_dir(state)


def scratch_path(path, plan_id, index):
    return path.with_name(f".engineering-sense-{plan_id}-{index}.tmp")


def rollback(target, journal, preview=False, display=True):
    data = json.loads(read(journal))
    ops, tag = checked_journal(target, data)
    reversible = {Path(path) for path, old, _ in ops if old is None}
    scratch_paths = {scratch_path(Path(path), tag, i) for i, (path, _, _) in enumerate(ops)}
    observed = []
    for index in reversed(range(len(ops))):
        path, old, new = ops[index]
        p = Path(path)
        scratch = scratch_path(p, tag, index)
        current = operation_snapshot(p, old, new)
        require(current == old or current == new, f"Recovery would overwrite a later change at {p}")
        if preview:
            temporary = snapshot(scratch)
            require(temporary is None or ("bytes" in temporary and scratch.stat().st_uid == os.getuid()),
                    f"Unexpected transaction scratch entry at {scratch}")
            if old is None and current is not None and "dir" in current:
                require(all(child in reversible or child in scratch_paths for child in p.iterdir()),
                        f"Recovery would remove a directory with later additions at {p}")
            observed.append([current, temporary])
            if current != old and display:
                print(f"restore {p}")
            if temporary is not None and display:
                print(f"remove transaction scratch file {scratch}")
            continue
        if checked(scratch).exists():
            require(scratch.is_file() and scratch.stat().st_uid == os.getuid(),
                    f"Unexpected transaction scratch entry at {scratch}")
            scratch.unlink()
        if current != old:
            set_path(p, current, old, scratch)
    if not preview:
        journal.unlink()
        fsync_dir(journal.parent)
    return observed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("install", "update", "remove", "status", "recover"))
    parser.add_argument("--runtime", required=True, choices=("claude", "codex"))
    parser.add_argument("--scope", required=True, choices=("user", "project"))
    parser.add_argument("--project")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--skill", choices=SKILLS)
    selection.add_argument("--all", action="store_true")
    parser.add_argument("--apply", metavar="PLAN_ID")
    args = parser.parse_args()
    require((args.scope == "project") == bool(args.project), "--project is required only for project scope.")
    requested = "all" if args.all else args.skill
    require(args.action in ("install", "update") or not requested, "Selection applies to install and update.")
    require(args.action != "install" or requested, "Install requires --skill or --all.")
    require(args.action != "status" or not args.apply, "Status is read only.")
    target = Target(args)
    journal = target.state / "pending.json"
    print(f"{args.runtime} {args.scope}: {target.project or target.config}")

    def execute():
        check_state(target.state)
        if args.action == "recover":
            raw = read(journal)
            preparation = target.state / ".journal.tmp"
            if not raw:
                unfinished = snapshot(preparation)
                require(unfinished and "bytes" in unfinished, "No interrupted operation.")
                fingerprint = digest(encode([target.identity, unfinished]))[:24]
                print(f"Discard uncommitted journal preparation: {preparation}")
                print(f"Recovery plan ID: {fingerprint}")
                if args.apply:
                    require(args.apply == fingerprint, "Recovery plan changed.")
                    set_path(preparation, unfinished, None, preparation)
                return
            observed = rollback(target, journal, preview=True)
            fingerprint = digest(encode([digest(raw), observed]))[:24]
            print(f"Recovery plan ID: {fingerprint}")
            if args.apply:
                require(args.apply == fingerprint, "Recovery plan changed.")
                rollback(target, journal)
            return
        require(snapshot(journal) is None, "Interrupted operation pending; run recover first.")
        require(snapshot(target.state / ".journal.tmp") is None, "An incomplete journal preparation needs inspection.")
        if args.action == "status" and not read(target.manifest):
            print("No managed installation at this scope.")
            return
        action = "update" if args.action == "status" else args.action
        ops = make_plan(target, action, requested)
        for path, old, _ in ops:
            if old is not None and "bytes" in old:
                metadata = Path(path).stat()
                require(metadata.st_uid == os.getuid() and os.access(path, os.W_OK)
                        and not old["mode"] & 0o7000, f"File is not writable as an ordinary owned file: {path}")
            parent = next((p for p in Path(path).parents if p.exists()), None)
            require(parent is not None and os.access(parent, os.W_OK | os.X_OK),
                    f"Destination is not writable: {path}")
        fingerprint = digest(encode([target.identity, action, ops]))[:24]
        record = transaction_record(target, action, ops, fingerprint) if ops else None
        show(ops, fingerprint)
        if args.action == "status":
            print(f"Recorded selection: {json.loads(read(target.manifest))['selection']}")
            print("Differences shown against this release. Runtime loading has not been checked.")
        if args.apply:
            require(args.apply == fingerprint, "Plan changed; preview again.")
            if record:
                transact(target, journal, record)
                print("Applied.")

    if args.apply:
        with locked(target.state):
            execute()
    else:
        execute()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("Installation interrupted. Use status to check for pending recovery.")
    except (Conflict, OSError, ValueError) as error:
        sys.exit(f"Installation stopped: {error}")
