"""Check the staged files in this small public teaching repository."""
from pathlib import Path
import json
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = {f"notebooks/week_{week}.ipynb" for week in range(1, 6)}
EXPECTED = NOTEBOOKS | {"README.md", ".gitignore", "pyproject.toml", "tools/check_public.py"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def inspect_notebook(name, content):
    nb = json.loads(content)
    if set(nb) != {"cells", "metadata", "nbformat", "nbformat_minor"} or nb["nbformat"] != 4:
        raise ValueError(f"{name} has an unexpected notebook structure")
    if set(nb["metadata"]) - {"kernelspec", "language_info"}:
        raise ValueError(f"{name} has extra notebook metadata")
    if not nb["cells"]:
        raise ValueError(f"{name} contains no cells")
    for idx, cell in enumerate(nb["cells"], 1):
        where = f"{name}, cell {idx}"
        if cell.get("cell_type") not in {"markdown", "code"}:
            raise ValueError(f"{where} has an unexpected cell type")
        if cell.get("attachments") or cell.get("metadata"):
            raise ValueError(f"{where} contains attachments or cell metadata")
        if cell.get("outputs") or cell.get("execution_count") is not None:
            raise ValueError(f"{where} has stored results or an execution count")
        source = "".join(cell["source"])
        if re.search(r"data:image/|attachment:|!\[.*?\]\(|<img\b", source, re.I):
            raise ValueError(f"{where} references an embedded image")
        if cell["cell_type"] == "code":
            compile(source, where, "exec")


def check():
    if Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != ROOT:
        raise ValueError("Use this project as its own Git repository")
    entries = [item for item in git("ls-files", "--stage", "-z").split(b"\0") if item]
    staged = set()
    for entry in entries:
        info, path = entry.split(b"\t", 1)
        mode, _, stage = info.split()
        if mode not in {b"100644", b"100755"} or stage != b"0":
            raise ValueError("Unexpected file type or unresolved merge")
        staged.add(path.decode("utf-8"))
    if staged != EXPECTED:
        raise ValueError(f"Check the file list. Extra {sorted(staged - EXPECTED)}. "
                         f"Missing {sorted(EXPECTED - staged)}.")
    for name in sorted(staged):
        content = git("show", f":{name}").decode("utf-8")
        if name in NOTEBOOKS:
            inspect_notebook(name, content)
        # Read this file from the index too, but avoid matching its own patterns.
        if name != "tools/check_public.py":
            if re.search(r"(?i)(?:/(?:Users|home|Volumes|mnt|workspace)/|[a-z]:[\\/]+Users[\\/]|file://)", content):
                raise ValueError(f"{name} may contain a machine-specific path")
            if re.search(r"(?i)(?:-----BEGIN [ A-Z]*PRIVATE KEY-----|github_pat_|gh[pousr]_[A-Za-z0-9]{20,}|(?:password|api[_-]?key|access[_-]?token)\s*[:=])", content):
                raise ValueError(f"{name} may contain a credential")
    print(f"PASS: {len(staged)} staged files, {len(NOTEBOOKS)} notebooks, no saved outputs or attachments.")
    print("Read the staged text yourself. This check cannot identify all confidential content or audit Git history.")


if __name__ == "__main__":
    try:
        check()
    except (ValueError, KeyError, SyntaxError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"STOP: {error}")
