"""Docker build and run execution."""

import subprocess

DOCKER_CONTAINER = "testbox"


def build_image(tag: str = DOCKER_CONTAINER) -> None:
    """Build the Docker image from the current directory."""
    cmd = ["docker", "build", "-t", tag, "."]
    try:
        subprocess.check_call(cmd)
    except FileNotFoundError:
        raise RuntimeError(
            "docker command not found. Please install Docker and ensure it is on your PATH."
        )
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(f"Docker build failed with exit code {exc.returncode}") from exc


def run_container(role: str, tag: str = DOCKER_CONTAINER) -> None:
    """Run the Docker container with the given role."""
    cmd = [
        "docker", "run",
        "-e", f"DOCKER_TEST_ROLE={role}",
        "--privileged=true",
        "-it", tag,
    ]
    try:
        subprocess.check_call(cmd)
    except FileNotFoundError:
        raise RuntimeError(
            "docker command not found. Please install Docker and ensure it is on your PATH."
        )
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(f"Docker run failed with exit code {exc.returncode}") from exc
