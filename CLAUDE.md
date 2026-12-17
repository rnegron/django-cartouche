# Working on django-cartouche

Cartouche edits Django translations in the browser when `DEBUG=True`. Saving an edit updates the local `.po` and `.mo` files.

## Development commands

Follow the [development instructions](README.md#development) to run the checks and browser tests. The [demo](README.md#try-the-demo) requires GNU gettext. Edits in the demo change the Spanish catalog in the repository.

## Commit messages

Run `uv run pre-commit install` once per clone. Commitizen checks that messages follow Conventional Commits. Use `uv run cz commit` for a guided commit.

Use `feat` for new behavior, `fix` for bug fixes and `perf` for performance improvements. Other types include `docs`, `style`, `refactor`, `test`, `build`, `ci` and `chore`.

The scope and body are optional. For example, `fix(editor): restore focus after cancellation` limits the scope to the editor. Mark a breaking change with `!`, as in `feat!: remove deprecated API`.

## How an edit works

- `tracking.py` records singular messages during a request, even when the translation matches the source. The message ID and context identify an entry.
- `middleware.py` adds the messages, CSRF token, save URL and editor assets to eligible HTML responses.
- `static/cartouche/editor.js` matches whole text nodes and skips ambiguous matches. After a successful save, it updates every copy of the edited label.
- `views.py` validates the request. `compiler.py` locates the catalog and serializes writes within the process. It runs `msgfmt` on a temporary copy before replacing the files.

See [Django settings](docs/configuration.md) and [editor controls](docs/editing.md).
