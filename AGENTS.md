# Repository Guidelines

## Project Structure

This repository is a server-rendered Django task list. The `config/` package holds project settings, root URLs, and the ASGI and WSGI entry points. The `tasks/` app owns the model, form, views, and URL patterns under the `tasks` namespace. Keep schema changes in `tasks/migrations/` and tests in `tasks/tests.py`. The page and its inline CSS live in `tasks/templates/tasks/task_list.html`. Local development uses SQLite and requires no frontend build.

The `task_list` view handles both showing the list and adding a task. A valid POST redirects back to the list, and an invalid one re-renders the page with the form errors. `task_toggle` accepts POST only and flips `is_done`.

`/admin/` is routed, but `Task` isn't registered there. `config/settings.py` is for local development only, with `DEBUG = True` and a generated secret key that's committed to the repository.

## Scope

The app is deliberately minimal. The "Not built yet" section of `README.md` lists the features left out on purpose, so don't add them unless asked. When you build one, remove it from that list.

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

## Foundry workflow

Features are built in four steps. Each step has instructions in `.foundry/workflow/`:

1. `1-spec.md`: agree what to build
2. `2-plan.md`: agree how to build it
3. `3-build.md`: write the code and tests
4. `4-verify.md`: check the result against the spec

When the user asks for one of these steps, read its file and follow it exactly. Do one step at a time, and wait for the user to ask for the next one. Specs and plans are in `specs/`.

Small fixes don't need the workflow unless the user asks for it.
