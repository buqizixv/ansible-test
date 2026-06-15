"""Command-line interface and orchestration for ansible-test."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Sequence

from ansible_test.generators import (
    generate_dockerfile,
    generate_inventory,
    generate_playbook,
)
from ansible_test.runner import build_image, run_tests


def _parse_args(
    argv: Sequence[str] | None = None,
) -> tuple[argparse.Namespace, list[str]]:
    """Parse known CLI arguments, returning them plus any extra passthrough args."""
    parser = argparse.ArgumentParser(
        prog="ansible-test",
        description="An Ansible Testing Framework for Humans",
    )
    parser.add_argument("role", help="Role to test")
    parser.add_argument(
        "--image", "-i", default="debian:stable", help="Docker Base Image"
    )
    parser.add_argument(
        "--family",
        "-f",
        default="Debian",
        choices=["Debian", "RedHat", "Gentoo"],
        help="ansible_os_family value for Base Image",
    )
    return parser.parse_known_args(argv)


def generate_files(context: dict[str, Any], project_dir: Path, test_dir: Path) -> None:
    """Generate the Dockerfile and the inventory/playbook for a test run.

    The Dockerfile is written to *project_dir* (the Docker build context), while
    the inventory and playbook are written to *test_dir*.
    """
    try:
        test_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise RuntimeError(
            f"Unable to create test directory '{test_dir}': {exc}"
        ) from exc

    generate_dockerfile(context, project_dir)
    generate_inventory(test_dir)
    generate_playbook(test_dir)


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point: generate test files, build the image, and run the tests."""
    args, extra_args = _parse_args(argv)

    project_dir = Path.cwd()
    test_dir = project_dir / ".ansible-test"

    context: dict[str, Any] = {
        "image": args.image,
        "family": args.family,
        "extra_args": extra_args,
    }

    try:
        generate_files(context, project_dir, test_dir)
        build_image(project_dir)
        run_tests(args.role)
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    return 0
