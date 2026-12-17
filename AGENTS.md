# Repository Guidelines

## Project Structure

Django Cartouche lets developers edit translations in the browser. Keep inline editing restricted to `DEBUG=True`.

- `src/cartouche/` contains the Django package. Start with `tracking.py` for translation capture, `middleware.py` for HTML injection, and `compiler.py` for updating and compiling `.po` files.
- `src/cartouche/static/cartouche/` holds the editor’s JavaScript and CSS.
- `demo/` contains a runnable Django project and sample translations in `demo/locale/`.
- `tests/` contains the test suite and its Django settings. `docs/` contains the MkDocs sources.

## Development Commands

Run these commands from the repository root.

- `uv sync --dev` installs the project and development dependencies.
- `uv run pre-commit install` installs the pre-commit and commit-message hooks. Run it once per clone.
- `(cd demo && uv run python manage.py runserver)` starts the demo.
- `(cd demo && uv run python manage.py compilemessages)` recompiles demo translations after manual catalog edits.
- `uv run mkdocs serve` previews documentation locally.
- `uv build` builds the wheel and source distribution.

## Coding Style

Use four-space indentation and Python 3.10-compatible syntax. Use `snake_case` for functions and modules and `PascalCase` for classes. Ruff targets 100 characters per line. Run `uv run ruff check src/` to lint code and check import order. Apply formatting with `uv run ruff format src/`.

## Testing

Use pytest and pytest-django with `tests.settings`. Name files `tests/test_<module>.py` and functions `test_<behavior>`. Put shared fixtures in `tests/conftest.py`. Run focused tests with `uv run pytest tests/test_views.py`. Run `uv run pytest --cov` before submitting. CI requires at least 90% coverage of `src/cartouche/`.

## Commits and Pull Requests

Follow Conventional Commits. Use a short imperative subject such as `fix: clear translation cache after save`. Use `feat:` for features and `docs:` for documentation. CI checks commit messages with Commitizen.

Complete the pull request template. Describe the change, select its type, summarize test updates, and link any resolved issue with `Fixes #123`. Update `CHANGELOG.md` and verify that pre-commit hooks pass.
