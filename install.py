#!/usr/bin/env python3
"""Offline, non-overwriting installer for the six local Codex skills."""
import argparse
import os
from pathlib import Path
import shutil
import sys
import tempfile

BASE = Path(__file__).resolve().parent
NAMES = ("yib-context-optimizer", "yib-smart-code-executor", "yib-project-memory",
         "yib-quality-gate", "yib-git-workflow", "yib-debugger")

def snapshot(folder):
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("Not a regular skill directory: " + str(folder))
    files = {}
    for p in folder.rglob("*"):
        if p.is_symlink():
            raise ValueError("Unexpected symlink: " + str(p))
        if p.is_file():
            files[p.relative_to(folder).as_posix()] = p.read_bytes()
        elif not p.is_dir():
            raise ValueError("Unexpected entry: " + str(p))
    return files

def exists(p):
    return p.exists() or p.is_symlink()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--skills-dir", type=Path, default=Path.home()/".agents"/"skills")
    ap.add_argument("--codex-home", type=Path,
                    default=Path(os.environ.get("CODEX_HOME") or Path.home()/".codex"))
    ap.add_argument("--with-agents", action="store_true",
                    help="Also create global AGENTS.md if absent (never overwrite)")
    ap.add_argument("--dry-run", action="store_true", help="Report changes only")
    args = ap.parse_args()
    dest = args.skills_dir.expanduser()
    codex_home = args.codex_home.expanduser()
    pending = []
    try:
        # Check every requested target before making any changes.
        for name in NAMES:
            src, dst = BASE/"skills"/name, dest/name
            content = snapshot(src)
            if "SKILL.md" not in content:
                raise ValueError("Missing SKILL.md: " + str(src))
            if exists(dst):
                if snapshot(dst) != content:
                    raise ValueError("Conflict; existing skill differs: " + str(dst))
                print("UNCHANGED", dst)
            else:
                pending.append((src, dst, True))
        if args.with_agents:
            src, dst = BASE/"AGENTS.md", codex_home/"AGENTS.md"
            if exists(codex_home/"AGENTS.override.md"):
                raise ValueError("AGENTS.override.md exists; review and merge manually.")
            if exists(dst):
                if dst.is_symlink() or not dst.is_file() or dst.read_bytes() != src.read_bytes():
                    raise ValueError("Conflict; merge existing AGENTS.md manually: " + str(dst))
                print("UNCHANGED", dst)
            else:
                pending.append((src, dst, False))
        for src, dst, directory in pending:
            print("WOULD INSTALL" if args.dry_run else "PLAN", dst)
        if args.dry_run:
            return 0
        # Stage complete copies on the destination filesystem. Never modify
        # existing skill/config contents; fail on conflicting targets.
        for src, dst, directory in pending:
            dst.parent.mkdir(parents=True, exist_ok=True)
            if directory:
                with tempfile.TemporaryDirectory(prefix=".codex-toolkit-", dir=dst.parent) as tmp:
                    staged = Path(tmp)/"payload"
                    shutil.copytree(src, staged)
                    # Claim destination exclusively; avoid replacing a preexisting
                    # directory (even an empty one) on POSIX.
                    try:
                        dst.mkdir()
                    except FileExistsError:
                        raise ValueError("Destination appeared: " + str(dst))
                    try:
                        shutil.copytree(staged, dst, dirs_exist_ok=True)
                    except Exception:
                        # Only the exclusively created destination is removed.
                        shutil.rmtree(dst)
                        raise
            else:
                # Exclusive file creation: an existing config cannot be replaced.
                data = src.read_bytes()
                with dst.open("xb") as handle:
                    handle.write(data)
            print("INSTALLED", dst)
        print("Done. Open Codex Skills or start a new session to use the skills.")
        return 0
    except (OSError, ValueError) as exc:
        print("ERROR:", exc, file=sys.stderr)
        print("No existing files were intentionally overwritten. Earlier successful installs may remain.",
              file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
