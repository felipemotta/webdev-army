"""Copy reviewed kit into a website without overwriting files. Python 3.11+."""
from pathlib import Path
import argparse
import shutil


def install(source: Path, target: Path) -> int:
    if target == source or source in target.parents:
        raise ValueError("Choose a website directory outside the kit")
    files = [source / "AGENTS.md", source / "CLAUDE.md"]
    for directory in ("agents", ".codex", ".claude", ".agents", "web-army", "project", "creative-library", "evaluation", "references"):
        files.extend(p for p in (source / directory).rglob("*") if p.is_file())
    conflicts = []
    for item in sorted(files):
        relative = item.relative_to(source)
        destination = target / relative
        if any(p.is_symlink() for p in [destination, *destination.parents] if p != target.parent):
            conflicts.append(str(relative) + " (symlink)")
            continue
        if destination.exists():
            if destination.is_file() and destination.read_bytes() == item.read_bytes():
                continue
            if relative.parts[0] == "project" and destination.is_file():
                print(f"PRESERVE {relative}")
                continue
            conflicts.append(str(relative))
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(item, destination)
        print(f"ADD {relative}")
    for path in conflicts:
        print(f"CONFLICT: {path}; review and merge manually")
    return 1 if conflicts else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("website", type=Path)
    args = parser.parse_args()
    raise SystemExit(install(Path(__file__).resolve().parents[1], args.website.absolute()))
