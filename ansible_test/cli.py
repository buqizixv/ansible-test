"""CLI entry point for ansible-test."""

import argparse
import sys
from pathlib import Path

from ansible_test.dockerfile import generate_dockerfile
from ansible_test.docker_runner import build_image, run_container
from ansible_test.resources import generate_inventory, generate_playbook, get_test_dir


def parse_args(argv: list[str] | None = None) -> tuple[argparse.Namespace, list[str]]:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Test Ansible roles inside Docker containers.",
    )
    parser.add_argument("role", help="Role to test")
    parser.add_argument(
        "--image", "-i",
        default="debian:stable",
        help="Docker Base Image (default: debian:stable)",
    )
    parser.add_argument(
        "--family", "-f",
        default="Debian",
        choices=["Debian", "RedHat", "Gentoo"],
        help="ansible_os_family value for Base Image",
    )
    return parser.parse_known_args(argv)


def main(argv: list[str] | None = None) -> None:
    """Run the full ansible-test workflow."""
    args, extra_args = parse_args(argv)

    context: dict[str, object] = {
        "image": args.image,
        "family": args.family,
        "extra_args": extra_args,
    }

    try:
        # Prepare test directory and generate files
        test_dir = get_test_dir()
        generate_dockerfile(context, output_dir=Path.cwd())
        generate_inventory(test_dir)
        generate_playbook(test_dir)

        # Build and run Docker container
        build_image()
        run_container(args.role)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
