import sys
import os
import click
from .api import fetch_problem
from .template import render


@click.group()
def main():
    """LeetCode CLI — manage your problem notes."""


@main.command()
@click.argument("slug")
@click.option(
    "--output-dir",
    "-o",
    default=".",
    show_default=True,
    help="Directory to save the markdown file.",
)
def create(slug: str, output_dir: str):
    """Create a markdown note for a LeetCode problem.

    SLUG is the problem's URL slug, e.g. boats-to-save-people.
    """
    click.echo(f"Fetching '{slug}' from LeetCode…")
    try:
        question = fetch_problem(slug)
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"Request failed: {e}", err=True)
        sys.exit(1)

    content = render(question)

    os.makedirs(output_dir, exist_ok=True)
    filename = f"{question['questionId']}-{slug}.md"
    filepath = os.path.join(output_dir, filename)

    if os.path.exists(filepath):
        click.confirm(f"'{filepath}' already exists. Overwrite?", abort=True)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    click.echo(f"Created: {filepath}")
