"""Runs run_fixtures with the standard staging, then replaces only the staged natural-technical-language skill
with the copy given in OLD_NTL. Usage: OLD_NTL=<dir> python3.13 -I run_with_old_ntl.py <es_repo> <cases> <out> [par]"""
import os, sys, shutil, runpy
from pathlib import Path
es = Path(sys.argv[1]); sys.path.insert(0, str(es / "tests/tools"))
import confined
orig = confined._stage_claude_config
def staged(conf):
    orig(conf)
    t = Path(conf) / "skills" / "natural-technical-language"
    shutil.rmtree(t); shutil.copytree(os.environ["OLD_NTL"], t)
    assert "When the reader can't ask" not in (t / "SKILL.md").read_text()
confined._stage_claude_config = staged
sys.argv = [str(es / "tests/tools/run_fixtures.py")] + sys.argv[2:]
runpy.run_path(sys.argv[0], run_name="__main__")
