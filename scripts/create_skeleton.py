"""Export a self-contained website template from the checked-out Army version."""
from pathlib import Path
import argparse
import shutil
import tempfile
from install import install
from validate_execution import validate_execution


def export(source, target):
    source = source.resolve()
    target = target.absolute()
    if target.exists() or target.resolve() == source or source in target.resolve().parents or target.resolve() in source.parents:
        raise ValueError('Choose a new, unused folder outside the core repository')
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='army-skeleton-', dir=target.parent) as temporary:
        stage = Path(temporary) / 'template'
        stage.mkdir()
        if install(source, stage):
            raise RuntimeError('Kit installation failed')
        for name in ('README.md', '.gitignore'):
            shutil.copyfile(source / 'skeleton' / name, stage / name)
        validate_execution(stage)
        if target.exists():
            raise ValueError('Destination appeared during export')
        stage.rename(target)
    print(f'Template exported to {target}. Review, initialize Git and publish as a GitHub template if desired.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    export(Path(__file__).resolve().parents[1], args.destination)
