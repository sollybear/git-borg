#!/usr/bin/env python3
"""List component files in a cloned repo as CSV rows. Reads only; runs nothing.

Usage:
  python3 -I inventory.py <repo_dir> <label> [--header] >> inventory.csv

Columns: repo, type, path, bytes
Types: skill (SKILL.md), agent, command, prompt, doc (other .md), code, config.
"""
import csv, os, sys

SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", ".venv",
             "__pycache__", ".next", "target"}
CODE = {".py", ".ts", ".tsx", ".js", ".mjs", ".go", ".rs", ".rb", ".java",
        ".kt", ".cs", ".sh", ".sql"}
CONFIG = {".json", ".yaml", ".yml", ".toml", ".xml"}


def kind(rel, name):
    low = "/" + rel.lower()
    ext = os.path.splitext(name)[1].lower()
    if name == "SKILL.md":
        return "skill"
    if ext == ".md":
        for k in ("agent", "command", "prompt"):
            if f"/{k}s/" in low or f"/{k}/" in low:
                return k
        return "doc"
    if ext in CODE:
        return "code"
    if ext in CONFIG:
        return "config"
    return None


def main():
    args = [a for a in sys.argv[1:] if a != "--header"]
    if len(args) != 2:
        sys.exit(__doc__)
    root, label = args
    w = csv.writer(sys.stdout)
    if "--header" in sys.argv:
        w.writerow(["repo", "type", "path", "bytes"])
    for d, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            p = os.path.join(d, f)
            if os.path.islink(p):
                continue
            rel = os.path.relpath(p, root)
            k = kind(rel, f)
            if k:
                w.writerow([label, k, rel, os.path.getsize(p)])


if __name__ == "__main__":
    main()
