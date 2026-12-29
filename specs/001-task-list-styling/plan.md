# Plan: task list styling

Status: approved
Approval date: 2026-12-29
Spec: [spec.md](spec.md)
Feature branch: 001-task-list-styling
Target branch: main

## Approach

All the styling goes in the inline `<style>` block in `tasks/templates/tasks/task_list.html`, where the page's CSS already lives. The model, form, views, URLs and settings don't change.

- **Markup:** wrap the heading, form and list in `<main class="card">`, and give the add form and task list a class each. The form still renders with `{{ form }}`, so Django keeps producing the label, error and accessibility attributes.
- **Colours:** define each colour once as a CSS custom property on `:root`, then override them inside `@media (prefers-color-scheme: dark)`. Setting `color-scheme: light dark` makes the browser's own controls and scrollbars match.
- **Layout:** the field and "Add task" sit side by side when there's room, and the button wraps below the field when there isn't. Long titles break within their row.
- **List styles:** the current `ul` and `li` rules also apply to Django's error list. Moving them to the task list's class stops the error message being styled as a task row.

### Proposed colours

These ratios are calculated from the hex values. Each colour is measured against the card, except button text, which is measured against the accent colour.

| Use | Light | Ratio | Dark | Ratio | Minimum |
| --- | --- | --- | --- | --- | --- |
| Page background | `#f3f4f6` | n/a | `#111418` | n/a | n/a |
| Card background | `#ffffff` | n/a | `#1c2128` | n/a | n/a |
| Text | `#1f2937` | 14.68 | `#e6e8eb` | 13.18 | 4.5 |
| Done tasks | `#5b6472` | 5.98 | `#a3abb6` | 6.98 | 4.5 |
| Error text | `#b91c1c` | 6.47 | `#ff9b93` | 7.99 | 4.5 |
| Field and button borders | `#767d89` | 4.15 | `#7d8693` | 4.40 | 3 |
| Accent and focus outline | `#1d4ed8` | 6.70 | `#8ab4f8` | 7.68 | 3 |
| "Add task" text | `#ffffff` | 6.70 | `#111418` | 8.76 | 4.5 |

## Skills and conventions

- `AGENTS.md`: keep the CSS inline in the template, use namespaced URLs, keep POST forms with CSRF tokens, use Django's `TestCase`, and name tests `test_<behavior>`.
- `~/.claude/skills/tbx-frontend-engineering/SKILL.md`: use semantic HTML, meet WCAG 2.2 AA, and don't use inline `style=""` attributes. Its Tailwind, HTMX, crispy forms and `static_src/` conventions don't apply, because this project has none of them.
- `~/.claude/skills/tbx-software-engineer/SKILL.md`: stick to the acceptance criteria, and test behaviour rather than implementation details.

## Tasks

- [x] **T1:** Add tests to `tasks/tests.py` for behaviour that must stay the same and isn't covered yet: task order, the field label, the "Done" and "Undo" button labels, the link between the error and the field, and a page with no scripts or external files. They should pass before the template changes. (Preserved behaviour, AC6)
- [x] **T2:** Add the card markup, colour properties, page layout and type for light mode, including the empty message. (AC1, AC8, AC9)
- [x] **T3:** Style the field, buttons, focus outline and error message. (AC3, AC4, AC6, AC8)
- [x] **T4:** Style the task rows, done tasks and long titles, and make the form wrap on narrow screens. (AC5, AC7)
- [x] **T5:** Add the dark mode colours. (AC2, AC8)
- [ ] **T6:** Run the full test suite and the browser checks below, and fix anything they find. (All criteria)
- [x] **T7:** Make the task order test check the page's HTML, so it fails if the template shows tasks in the wrong order. (Review 1, F1)

## Checks

The tests can't see colours or layout, so the visual criteria need a browser. Adding a browser testing tool for one page would be a lot of extra setup, so these checks are manual.

**Automated:** `uv run python manage.py test`

**Browser setup:** save some sample tasks as a fixture outside the repository, then run `uv run python manage.py testserver <fixture path> --addrport 8123`. This uses a temporary database, so your own tasks in `db.sqlite3` aren't touched. The fixture needs a task to do, a done task and one with a 200-character title that has no spaces. For AC9, use a second fixture containing only `[]`, because `testserver` won't start without one.

Use the browser's developer tools to switch between light and dark mode and to set the page width.

| Criterion or preserved behaviour | Command or manual steps |
| --- | --- |
| AC1 | Open the page in light mode. Check that the heading, form and list are in a white card on pale grey. |
| AC2 | Switch the emulated colour scheme to dark, then back. Check the page, card, text, field and buttons each time. |
| AC3 | Check that the field and buttons share a style, and only "Add task" is filled. |
| AC4 | Press Tab through the field and every button, in both modes. |
| AC5 | Compare a done task with one still to do, in both modes. |
| AC6 | T1 test for the link between the error and the field. In the browser, submit a title of spaces in both modes. An empty field won't work here, because the browser blocks it before the page can show its own error. |
| AC7 | Set the width to 320px. Check that `document.documentElement.scrollWidth` is no more than 320 and nothing overlaps. Repeat with the error showing. |
| AC8 | Recalculate the ratios from the final colours, and confirm in developer tools that the page uses those colours. |
| AC9 | Existing `test_empty_list`, then open the page with no tasks in both modes. |
| Adding and rejecting tasks | Existing `test_add_task` and `test_blank_title_is_rejected` |
| Done and Undo | Existing `TaskToggleTests` |
| Wording, order and labels | T1 tests, plus a review of the template diff |
| No JavaScript, frontend build or external files | T1 test, plus a check that the diff adds no dependencies |

Run every check in Chrome and repeat AC1 to AC7 in Safari. Firefox and Edge aren't in this machine's Applications folder, so record them as not checked unless someone tests them elsewhere.

## Baseline

Run on 2026-12-29, before any changes to the app.

| Command | Result |
| --- | --- |
| `uv run python manage.py test` | 7 tests passed |
| `uv run python manage.py check` | No issues |
| `uv run python manage.py makemigrations --check --dry-run` | No changes detected |
| `uv run python manage.py testserver` with a one-task fixture | Page loaded with the task, and `db.sqlite3` was unchanged |

There are no existing failures. The project has no linter, formatter or browser tests, so none were run.

## Risks

- **Django's form markup:** the CSS relies on the HTML that `{{ form }}` produces, including the `errorlist` class. A future Django upgrade could change it and affect the styling, but the form would still work.
- **Browser differences:** Safari and Firefox style fields and buttons differently from Chrome, so a check in one browser isn't enough to confirm the others.
- **High contrast mode:** Windows can replace the page's colours. Using real borders and outlines, rather than shadows or background colour alone, keeps the controls visible.

No filters, navigation state, search or CMS editing are affected, and there's no database change.

## Review and repairs

### Build checks, 2026-12-29

- All 12 tests pass. The five new ones also passed before the template changed, as planned.
- The visual checks ran in headless Chrome 159, with emulated light and dark modes, at 320px and 1000px wide. At 320px the page was 320px wide with nothing overlapping, with and without the error showing.
- The colours the browser computed match the table above, so the ratios still hold.
- `testserver` needs a fixture even for an empty list, so the browser setup now uses an empty one.
- Safari isn't checked. It couldn't be controlled automatically, so someone needs to check it by hand.
- Firefox and Edge aren't checked, as agreed.

### Review 1, 2026-12-29

All nine criteria passed in headless Chrome 159, and all 12 tests passed.

- **F1 (fixed in T7):** the order test read the view's data rather than the page, so it still passed when the template reversed the list.
- **F2 (for the developer to consider):** the "Add task" and "No tasks yet." tests match part of a phrase, so they'd miss words added after it.
- **F3 (no change):** no test fails if the `done` class is removed. The approved plan leaves visual checks to the browser.
- Safari, Firefox and Edge weren't checked.

### Review 2, 2026-12-29

All nine criteria passed again in headless Chrome 159, all 12 tests passed, and the T7 fix was confirmed. Nothing needs a repair, so the review loop stops here. The two points left for the developer are F2 and F3 from review 1.

T6 stays open until someone has checked AC1 to AC7 in Safari.
