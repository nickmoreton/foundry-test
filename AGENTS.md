# Repository Guidelines

## Project Structure

This repository is a server-rendered Django task list. The `config/` package holds project settings, root URLs, and the ASGI and WSGI entry points. The `tasks/` app owns the model, form, views, and URL patterns under the `tasks` namespace. Keep schema changes in `tasks/migrations/` and tests in `tasks/tests.py`. The page and its inline CSS live in `tasks/templates/tasks/task_list.html`. Local development uses SQLite and requires no frontend build.

## Build, Test, and Development Commands

Use uv with Python 3.14, as pinned in `.python-version`. Run these commands from the repository root.

- `uv sync` installs the locked dependencies. Use `uv add <package>` to add a dependency and commit the updated `pyproject.toml` and `uv.lock`.
- `uv run python manage.py migrate` applies migrations to the local SQLite database.
- `uv run python manage.py runserver` serves the task list at `http://127.0.0.1:8000/`.
- `uv run python manage.py makemigrations tasks` generates a migration after changing the task model.
- `uv run python manage.py test` runs the full suite.

## Coding Style and Naming

Match the existing Python style with four-space indentation, single-quoted strings, `snake_case` functions, and `PascalCase` classes. Use namespaced URL names such as `tasks:list` and `tasks:toggle` in redirects, templates, and tests. Keep state-changing actions behind POST forms with CSRF tokens. The repository has no configured linter or formatter.

## Testing Guidelines

Use Django’s `TestCase` and test client. Name methods `test_<behavior>` and group them by feature, as in `TaskListTests` and `TaskToggleTests`. Cover success and failure paths when changing form handling or task state. Run a single test with `uv run python manage.py test tasks.tests.TaskListTests.test_add_task`. There is no configured coverage threshold.

## Commits and Pull Requests

Follow the history’s short, imperative commit subjects, such as `Add tasks app for listing, adding and completing tasks`. In the pull request, summarize the change, report test results, link any related issue, and include a screenshot for visible changes. Update the README if setup steps or supported features change.
