#!/usr/bin/env python
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def ensure_local_venv_on_path():
    for venv_dir in (BASE_DIR / 'venv', BASE_DIR / '.venv'):
        if not venv_dir.exists():
            continue

        site_packages_candidates = [
            venv_dir / 'Lib' / 'site-packages',
            venv_dir / 'lib',
        ]

        for candidate in site_packages_candidates:
            if candidate.exists() and str(candidate) not in sys.path:
                sys.path.insert(0, str(candidate))

        for candidate in venv_dir.glob('lib/python*/site-packages'):
            if candidate.exists() and str(candidate) not in sys.path:
                sys.path.insert(0, str(candidate))


def main():
    ensure_local_venv_on_path()
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and available on your PYTHONPATH?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()