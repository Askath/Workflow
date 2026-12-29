"""Install Workflow skills into one project. Never update global skills."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
action, directory, extras = sys.argv[1:]
project = Path(directory).expanduser().resolve(strict=True)
if not project.is_dir() or project == root or project == Path.home():
    sys.exit("Choose a target project outside the Workflow root.")

catalog = {p.parent.name: p.parent for p in (root / "skills").glob("*/*/SKILL.md")}
selected = {"clean-code", "commit", *extras.split()}
package = project / "package.json"
if package.exists():
    data = json.loads(package.read_text())
    deps = set(data.get("dependencies", {})) | set(data.get("devDependencies", {}))
    if "@angular/core" in deps:
        selected.add("angular-file-structure")
    if "electron" in deps:
        selected.add("electron-apps")
    if deps & {"playwright", "@playwright/test"}:
        selected.add("playwright-best-practices")
    if deps & {"@angular/core", "react", "vue", "svelte", "electron", "next"}:
        selected.add("frontend-design")
    if "@docmd/core" in deps or "docmd" in deps:
        selected.update({"docmd-skills", "docmd-writer"})
    if (project / ".idea").exists() and any(d.startswith("@storybook/") for d in deps):
        selected.update(p.name for p in (root / "skills/storybook").iterdir() if p.is_dir())
cargo = project / "Cargo.toml"
if cargo.exists() and re.search(r"(?m)^\s*axum\s*[.=]", cargo.read_text()):
    selected.add("axum-development")
if selected - catalog.keys():
    sys.exit("Unknown skills: " + ", ".join(sorted(selected - catalog.keys())))

local = project / ".agents/skills"
if local.resolve() != local:
    sys.exit("Refusing to write through a linked skills directory.")
locations = [local, project / ".codex/skills", Path.home() / ".agents/skills",
             Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "skills"]
marker = ".workflow-sha256"


def digest(folder):
    result = hashlib.sha256()
    for path in sorted(folder.rglob("*")):
        if path.is_symlink():
            return None
        if path.is_file() and path != folder / marker:
            result.update(path.relative_to(folder).as_posix().encode() + b"\0")
            result.update(hashlib.sha256(path.read_bytes()).digest())
    return result.hexdigest()


pending = []
for name in sorted(selected):
    source = catalog[name]
    target = local / name
    copies = [base / name for base in locations if (base / name).exists() or (base / name).is_symlink()]
    expected = digest(source)
    if not expected or len(copies) > 1:
        status = "duplicate" if expected else "linked-source"
    elif not copies:
        status = "missing"
    else:
        copy = copies[0]
        actual = None if copy.is_symlink() else digest(copy)
        stamp = copy / marker
        if actual == expected:
            status = "current"
        elif copy == target and actual and stamp.is_file() and stamp.read_text() == actual:
            status = "outdated"
        else:
            status = "conflict"
    if (status == "missing" and action != "doctor") or (status == "outdated" and action == "update"):
        local.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=local) as tmp:
            new = Path(tmp) / "new"
            shutil.copytree(source, new)
            (new / marker).write_text(expected)
            old = Path(tmp) / "old"
            if status == "outdated":
                target.rename(old)
            try:
                new.rename(target)
            except OSError:
                if old.exists():
                    old.rename(target)
                raise
        status = "installed" if status == "missing" else "updated"
    print(status, name)
    if status not in {"installed", "updated", "current"}:
        pending.append(name)

instructions = project / "AGENTS.md"
if action == "setup":
    if not instructions.exists() and not instructions.is_symlink():
        with instructions.open("x") as output:
            output.write((root / "AGENTS.template.md").read_text())
        print("Created AGENTS.md. Fill in the project details.")
    else:
        print("Preserved AGENTS.md. Review the template for missing guidance.")
if action == "doctor":
    if not instructions.is_file() or re.search(r"<(FEDER_PROJECT_ID|STACK|JUST_RECIPES)>", instructions.read_text()):
        pending.append("AGENTS.md project details")
    if not any((project / f).is_file() for f in ("justfile", "Justfile", ".justfile")):
        pending.append("project justfile")
if pending:
    sys.exit("Review: " + ", ".join(pending))
