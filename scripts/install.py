"""Install the versioned Army in a website root without overwriting files. Python 3.11+."""
from pathlib import Path
import argparse
import shutil

DIRECTORIES = ('agents', '.codex', '.claude', '.agents', '.opencode', 'web-army',
               'project', 'creative-library', 'evaluation', 'references', '.devcontainer')
FILES = ('AGENTS.md', 'CLAUDE.md', 'opencode.json', 'compose.yaml',
         'scripts/army.py', 'scripts/validate_execution.py')


def kit_files(source):
    files = [source / name for name in FILES]
    for directory in DIRECTORIES:
        folder = source / directory
        if not folder.is_dir():
            raise ValueError(f'Missing kit directory: {directory}')
        files.extend(p for p in folder.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc')
    return sorted(files)


def install(source: Path, target: Path) -> int:
    source, target = source.resolve(), target.absolute()
    if target.resolve() == source or source in target.resolve().parents or target.resolve() in source.parents:
        raise ValueError('Choose a website directory separate from the kit')
    if target.exists() and not target.is_dir():
        raise ValueError('Target must be a directory')
    plan, conflicts = [], []
    for item in kit_files(source):
        relative = item.relative_to(source)
        destination = target / relative
        if not item.is_file() or any(p.is_symlink() for p in [item, *item.parents]):
            conflicts.append(f'{relative} (missing or symlink source)')
            continue
        if any(p.is_symlink() for p in [destination, *destination.parents]):
            conflicts.append(f'{relative} (symlink destination)')
            continue
        if any(p.exists() and not p.is_dir() for p in destination.parents):
            conflicts.append(f'{relative} (parent is not directory)')
            continue
        if destination.exists():
            if destination.is_file() and (destination.read_bytes() == item.read_bytes() or relative.parts[0] == 'project'):
                continue
            conflicts.append(str(relative))
            continue
        plan.append((item, destination))
    if conflicts:
        for path in conflicts:
            print(f'CONFLICT: {path}; review and merge manually')
        print('No files copied.')
        return 1
    created = []
    try:
        for item, destination in plan:
            destination.parent.mkdir(parents=True, exist_ok=True)
            # Exclusive creation avoids overwriting a file created after preflight.
            with destination.open('xb') as out:
                created.append(destination)
                out.write(item.read_bytes())
            print(f'ADD {destination.relative_to(target)}')
    except BaseException:
        for path in reversed(created):
            path.unlink(missing_ok=True)
        raise
    return 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('website', type=Path)
    args = parser.parse_args()
    raise SystemExit(install(Path(__file__).resolve().parents[1], args.website))
