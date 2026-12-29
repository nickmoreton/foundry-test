# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

uv manages the environment, so run everything through `uv run` and add packages with `uv add`.

```sh
uv sync                                  # install dependencies
uv run python manage.py migrate          # create or update the local SQLite database
uv run python manage.py runserver        # http://127.0.0.1:8000/
uv run python manage.py makemigrations   # after changing models

uv run python manage.py test             # all tests
uv run python manage.py test tasks.tests.TaskListTests.test_add_task   # one test
```

No linter or formatter is configured.

## Architecture

This is a server-rendered Django app with no JavaScript or front-end build. `config/` is the project package (settings and root URLs), and `tasks/` is the only app, mounted at `/` under the `tasks` URL namespace.

- `task_list` handles both showing the list and adding a task. A valid POST redirects back to the list, and an invalid one re-renders the page with the form errors.
- `task_toggle` accepts POST only and flips `is_done`, so each task in the template has its own small form with a CSRF token.
- The page's CSS is inline in `tasks/templates/tasks/task_list.html`. There are no static files or base template.

## Scope

The app is deliberately minimal. The "Not built yet" section of `README.md` lists the features left out on purpose, so don't add them unless asked. When you build one, remove it from that list.

`/admin/` is routed, but `Task` isn't registered there. `config/settings.py` is for local development only, with `DEBUG = True` and a generated secret key that's committed to the repo.
