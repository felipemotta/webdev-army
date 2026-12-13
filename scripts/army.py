"""Inspect and launch the Army in the current website workspace. Python 3.11+."""
from pathlib import Path
import argparse
import shutil
import subprocess
import sys
import os
from validate_execution import validate_execution

ROOT = Path(__file__).resolve().parents[1]
ENGINES = {'codex': '@openai/codex', 'claude': '@anthropic-ai/claude-code', 'opencode': '@opencode/cli'}


def doctor():
    print('WebDev Army', (ROOT / 'web-army/VERSION').read_text().strip())
    print('Workspace:', ROOT)
    validate_execution(ROOT)
    for tool in ('git', 'node', 'npm', 'codex', 'claude', 'opencode', 'ollama', 'chromium', 'docker'):
        print(f'{tool:12} {"AVAILABLE" if shutil.which(tool) else "NOT FOUND (optional depending on mode)"}')
    print('Authentication, billing, model availability, native agent discovery and browser execution: NOT VERIFIED.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('doctor', help='Inspect tools; no network or AI calls')
    start = sub.add_parser('start', help='Launch an already installed engine interactively')
    start.add_argument('engine', choices=ENGINES)
    setup = sub.add_parser('setup', help='Print the official npm installation command; no automatic install')
    setup.add_argument('engine', choices=ENGINES)
    preview = sub.add_parser('preview', help='Serve static files from a chosen public website directory')
    preview.add_argument('directory', type=Path, help='Public build directory, not repository root')
    preview.add_argument('--port', type=int, default=4173)
    preview.add_argument('--bind', choices=['127.0.0.1','0.0.0.0'], default='127.0.0.1')
    args = parser.parse_args()
    if args.command == 'doctor':
        doctor()
        return 0
    if args.command == 'setup':
        print(f'Review and run: npm install -g {ENGINES[args.engine]}')
        print('Use a reviewed @version if reproducibility matters; see provider installation/authentication docs.')
        return 0
    if args.command == 'start':
        validate_execution(ROOT)
        exe = shutil.which(args.engine)
        if not exe:
            print(f'Engine not installed. Run: python scripts/army.py setup {args.engine}', file=sys.stderr)
            return 1
        print(f'Launching {args.engine} in {ROOT}. Select authentication/model in the engine; no fallback is configured.', flush=True)
        # No user-supplied shell arguments. Windows npm shims are resolved by the OS.
        return subprocess.call([exe], cwd=ROOT)
    directory = (ROOT / args.directory).resolve()
    if directory == ROOT or not directory.is_relative_to(ROOT) or not directory.is_dir():
        parser.error('Choose a public website subdirectory inside this workspace (e.g. dist).')
    if not 1 <= args.port <= 65535:
        parser.error('Invalid port')
    print('Only use a directory containing public output, no secrets or private files.', flush=True)
    return subprocess.call([sys.executable, '-m', 'http.server', str(args.port), '--bind', args.bind,
                            '--directory', str(directory)], cwd=ROOT)


if __name__ == '__main__':
    raise SystemExit(main())
