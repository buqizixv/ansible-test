"""Dockerfile generation from Jinja2 templates."""

from pathlib import Path

from jinja2 import Template

from ansible_test.resources import read_resource


def generate_dockerfile(context: dict[str, object], output_dir: Path | None = None) -> Path:
    """Render the Dockerfile template and write it to disk.

    Args:
        context: Template variables (image, family, extra_args).
        output_dir: Directory to write the Dockerfile into. Defaults to cwd.

    Returns:
        Path to the rendered Dockerfile.
    """
    template_text = read_resource("resources/Dockerfile.j2")
    rendered = Template(template_text).render(context)

    output_path = (output_dir or Path.cwd()) / "Dockerfile"
    try:
        output_path.write_text(rendered, encoding="utf-8")
    except OSError as exc:
        raise RuntimeError(f"Failed to write Dockerfile to {output_path}: {exc}") from exc

    return output_path
