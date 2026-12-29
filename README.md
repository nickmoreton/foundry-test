# Task list

A basic task list built with Django. You can add tasks, and mark them as done or not done.

## Running it locally

You'll need [uv](https://docs.astral.sh/uv/).

```sh
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

Then open http://127.0.0.1:8000/.

## Running the tests

```sh
uv run python manage.py test
```

## Not built yet

- Editing and deleting tasks
- Due dates and priorities
- Filtering, search and pagination
- User accounts (everyone currently shares one list)
- Managing tasks in the Django admin
- Production settings (the current ones are for local development only)
