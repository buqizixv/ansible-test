"""Build and run the Docker container that executes the Ansible role."""

from __future__ import annotations

import subprocess
from pathlib import Path

DOCKER_CONTAINER = "testbox"


def build_image(context_dir: Path, tag: str = DOCKER_CONTAINER) -> None:
    """Build the Docker image for the test container from *context_dir*."""
    _run(["docker", "build", "-t", tag, str(context_dir)])


def run_tests(role: str, tag: str = DOCKER_CONTAINER) -> None:
    """Run the test container, executing the Ansible *role* inside it."""
    _run(
        [
            "docker",
            "run",
            "-e",
            f"DOCKER_TEST_ROLE={role}",
            "--privileged=true",
            "-it",
            tag,
        ]
    )


def _run(command: list[str]) -> None:
    """Execute *command*, translating failures into clear ``RuntimeError``s."""
    try:
        subprocess.check_call(command)
    except FileNotFoundError as exc:
        raise RuntimeError(
            "Could not find the 'docker' executable. "
            "Is Docker installed and available on your PATH?"
        ) from exc
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(
            f"Command '{' '.join(command)}' failed with exit code {exc.returncode}."
        ) from exc
