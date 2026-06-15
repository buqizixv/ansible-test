"""Render the Dockerfile, inventory, and playbook used for a test run.

The Dockerfile is rendered from a Jinja2 template; the inventory and playbook
are copied verbatim from the bundled package resources.
"""

from __future__ import annotations

from importlib.resources import files
from pathlib import Path
from typing import Any

from jinja2 import Template


def _read_resource(name: str) -> str:
    """Return the text contents of a resource bundled under ``resources/``."""
    resource = files("ansible_test").joinpath("resources").joinpath(name)
    try:
        return resource.read_text(encoding="utf-8")
    except (FileNotFoundError, OSError) as exc:
        raise RuntimeError(f"Unable to read bundled resource '{name}': {exc}") from exc


def _write_file(path: Path, contents: str) -> Path:
    """Write *contents* to *path*, raising a clear error on failure."""
    try:
        path.write_text(contents, encoding="utf-8")
    except OSError as exc:
        raise RuntimeError(f"Unable to write '{path}': {exc}") from exc
    return path


def generate_dockerfile(context: dict[str, Any], dest_dir: Path) -> Path:
    """Render ``Dockerfile.j2`` with *context* and write it into *dest_dir*.

    Returns the path to the rendered Dockerfile.
    """
    template = Template(_read_resource("Dockerfile.j2"))
    rendered = template.render(context)
    return _write_file(dest_dir / "Dockerfile", rendered)


def generate_inventory(dest_dir: Path) -> Path:
    """Copy the bundled ``inventory.yml`` into *dest_dir*."""
    return _write_file(dest_dir / "inventory.yml", _read_resource("inventory.yml"))


def generate_playbook(dest_dir: Path) -> Path:
    """Copy the bundled ``playbook.yml`` into *dest_dir*."""
    return _write_file(dest_dir / "playbook.yml", _read_resource("playbook.yml"))
