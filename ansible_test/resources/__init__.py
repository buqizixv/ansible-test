"""Resource file helpers – inventory, playbook, and template loading."""

from pathlib import Path

try:
    # Python 3.9+
    from importlib.resources import files

    def read_resource(relative_path: str) -> str:
        """Read a packaged resource file and return its text content."""
        resource = files("ansible_test").joinpath(relative_path)
        try:
            return resource.read_text(encoding="utf-8")
        except OSError as exc:
            raise RuntimeError(f"Failed to read resource '{relative_path}': {exc}") from exc

except ImportError:
    # Python 3.7-3.8 fallback
    from importlib.resources import read_text as _read_text

    def read_resource(relative_path: str) -> str:  # type: ignore[misc]
        """Read a packaged resource file and return its text content."""
        # importlib.resources.read_text needs a package + resource name
        parts = relative_path.rsplit("/", 1)
        if len(parts) == 2:
            package = f"ansible_test.{parts[0].replace('/', '.')}"
            name = parts[1]
        else:
            package = "ansible_test"
            name = parts[0]
        try:
            return _read_text(package, name, encoding="utf-8")
        except OSError as exc:
            raise RuntimeError(f"Failed to read resource '{relative_path}': {exc}") from exc


ANSIBLE_TESTDIR_NAME = ".ansible-test"


def get_test_dir(base_dir: Path | None = None) -> Path:
    """Return the .ansible-test working directory, creating it if needed."""
    test_dir = (base_dir or Path.cwd()) / ANSIBLE_TESTDIR_NAME
    try:
        test_dir.mkdir(exist_ok=True)
    except OSError as exc:
        raise RuntimeError(f"Failed to create test directory {test_dir}: {exc}") from exc
    return test_dir


def generate_inventory(test_dir: Path) -> Path:
    """Copy the inventory resource into the test directory."""
    content = read_resource("resources/inventory.yml")
    dest = test_dir / "inventory.yml"
    try:
        dest.write_text(content, encoding="utf-8")
    except OSError as exc:
        raise RuntimeError(f"Failed to write inventory to {dest}: {exc}") from exc
    return dest


def generate_playbook(test_dir: Path) -> Path:
    """Copy the playbook resource into the test directory."""
    content = read_resource("resources/playbook.yml")
    dest = test_dir / "playbook.yml"
    try:
        dest.write_text(content, encoding="utf-8")
    except OSError as exc:
        raise RuntimeError(f"Failed to write playbook to {dest}: {exc}") from exc
    return dest
