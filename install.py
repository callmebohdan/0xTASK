#!/usr/bin/env python3
"""Install the 0xTASK skill for Codex, Claude Code, and shared Agent Skills."""

import argparse
import os
import sys
import tempfile
from pathlib import Path

# Keep this protocol identifier lowercase to match SKILL.md and the skill directory.
SKILL_NAME = "0xtask"
SOURCE = Path(__file__).resolve().parent / "SKILL.md"


def default_codex_dir() -> Path:
    codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")).expanduser()
    return codex_home / "skills"


def default_claude_dir() -> Path:
    config_dir = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude")).expanduser()
    return config_dir / "skills"


def default_shared_dir() -> Path:
    return Path.home() / ".agents" / "skills"


def install(source: Path, targets: list[tuple[str, Path]], upgrade: bool) -> int:
    content = source.read_bytes()
    conflicts: list[Path] = []
    destinations = [(label, root / SKILL_NAME) for label, root in targets]

    if len({path.resolve() for _, path in destinations}) != len(destinations):
        print("Install destinations must be distinct.", file=sys.stderr)
        return 2

    for _, destination in destinations:
        skill_file = destination / "SKILL.md"
        if destination.is_symlink() or (destination.exists() and not destination.is_dir()):
            conflicts.append(destination)
        elif skill_file.is_symlink():
            conflicts.append(skill_file)
        elif destination.exists() and skill_file.is_file() and skill_file.read_bytes() == content:
            continue
        elif destination.exists() and not upgrade:
            conflicts.append(destination)

    if conflicts:
        print("Refusing to replace existing skill paths:", file=sys.stderr)
        for path in conflicts:
            print(f"  {path}", file=sys.stderr)
        print("Review them, then rerun with --upgrade to replace only SKILL.md.", file=sys.stderr)
        return 1

    for label, destination in destinations:
        destination.mkdir(parents=True, exist_ok=True)
        skill_file = destination / "SKILL.md"
        if skill_file.is_file() and skill_file.read_bytes() == content:
            print(f"Already current for {label}: {destination}")
            continue

        temporary = None
        try:
            with tempfile.NamedTemporaryFile(dir=destination, prefix=".0xTASK-", suffix=".tmp", delete=False) as staged:
                temporary = Path(staged.name)
                staged.write(content)
            os.replace(temporary, skill_file)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
        print(f"Installed for {label}: {destination}")

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install 0xTASK for the current user without replacing divergent copies by default."
    )
    parser.add_argument("--codex-skills-dir", type=Path, default=default_codex_dir())
    parser.add_argument("--claude-skills-dir", type=Path, default=default_claude_dir())
    parser.add_argument("--shared-skills-dir", type=Path, default=default_shared_dir())
    parser.add_argument(
        "--upgrade",
        action="store_true",
        help="replace only the installed SKILL.md files; preserve other files",
    )
    args = parser.parse_args()

    if not SOURCE.is_file():
        print(f"Skill source not found: {SOURCE}", file=sys.stderr)
        return 2

    targets = [
        ("Codex", args.codex_skills_dir.expanduser().resolve()),
        ("Claude Code", args.claude_skills_dir.expanduser().resolve()),
        ("shared Agent Skills", args.shared_skills_dir.expanduser().resolve()),
    ]
    try:
        return install(SOURCE, targets, args.upgrade)
    except OSError as exc:
        print(f"Install failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
