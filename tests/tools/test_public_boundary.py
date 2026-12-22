"""Release check: nothing in the collection depends on, configures or names the private confinement harness.
Run: python3 -I -m unittest discover -s tests/tools -p 'test_*.py'"""
import os
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SELF = Path(__file__).resolve()
# The harness's package, environment variables and execution identities all start with this token; "collaboration"
# and similar words don't match.
HARNESS = re.compile(r"\bcollab(?![a-z])", re.IGNORECASE)
IMPORT = re.compile(r"^\s*(?:from|import)\s+(?:collab|confined)\b", re.MULTILINE)


class PublicBoundary(unittest.TestCase):
    def test_no_private_harness_references(self):
        hits = []
        for root, dirs, names in os.walk(REPO):
            dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
            for name in names:
                path = Path(root, name)
                if path.resolve() == SELF:
                    continue
                try:
                    text = path.read_text(encoding="utf-8")
                except (UnicodeDecodeError, OSError):
                    continue
                for pattern in (HARNESS, IMPORT):
                    for m in pattern.finditer(text):
                        line = text.count("\n", 0, m.start()) + 1
                        hits.append(f"{path.relative_to(REPO)}:{line}")
        self.assertEqual(hits, [], "private harness references: " + ", ".join(sorted(set(hits))))


if __name__ == "__main__":
    unittest.main()
