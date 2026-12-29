# Verification: task list styling

Date: 2026-12-29
Review number: 2
Candidate (HEAD and working-tree state, if available): HEAD `c8dd8ae` on `main`, with uncommitted changes to `tasks/templates/tasks/task_list.html` (SHA-1 `d899714`) and `tasks/tests.py` (SHA-1 `0dae43d`). `specs/` is untracked.

No criterion failed in Chrome. Safari, Firefox and Edge weren't checked. There are no findings that need a repair.

## Acceptance criteria

These results are for headless Chrome 159, with light and dark mode emulated. The page ran on `testserver` with five sample tasks, two of them with 200-character titles and no spaces. A second server had no tasks.

| Criterion | Result | Evidence |
| --- | --- | --- |
| AC1 | pass | In light mode, the heading, form and list sit in a white card (`#ffffff`) on pale grey (`#f3f4f6`). Checked in a screenshot and in the computed styles. |
| AC2 | pass | In dark mode, the page is `#111418`, and the card, field and "Done" and "Undo" buttons are `#1c2128` with light text. "Add task" is light blue with dark text. Changing the emulated setting changed the page background without a reload. The page has no toggle. |
| AC3 | pass | The field and buttons have the same height (44px), corner radius (8px), border width and font size. "Add task" is the only button filled with the accent colour. |
| AC4 | pass | Pressing Tab reached the field and every button in both modes. Each showed a solid 3px outline with a 2px gap. The field and first two buttons also showed it with the error on the page, at 320px and 1000px. |
| AC5 | pass | Done titles are struck through and quieter than the others: `#5b6472` against `#1f2937` in light mode, and `#a3abb6` against `#e6e8eb` in dark mode. |
| AC6 | pass | Submitting a title of spaces showed "This field is required." between the label and the field. It was red (`#b91c1c`) in light mode and pale red (`#ff9b93`) in dark mode. |
| AC7 | pass | At 320px, the page's scroll width was 320px in both modes, with and without the error. No text or controls overlapped or left the card. The page with no tasks was also 320px wide. |
| AC8 | pass | Ratios were calculated from the colours Chrome computed. The lowest text ratio was 5.98:1 in light mode and 6.98:1 in dark mode, both for done tasks. Field borders were 4.15:1 and 4.40:1, and focus outlines were 6.70:1 and 7.68:1. |
| AC9 | pass | With no tasks, "No tasks yet." appeared inside the card in both modes, in the same font, size and colour as the task titles. |

## Existing behaviour

| Behaviour | Result | Evidence |
| --- | --- | --- |
| Adding a task | pass | Typing a title and pressing Enter returned to the list, with the new task last. |
| Rejecting a blank title | pass | A title of spaces showed the error. `test_blank_title_is_rejected` confirms nothing is saved. |
| "Done" and "Undo" | pass | Each button switched the task's state and returned to the list. |
| Wording and order | pass | The template diff changes no wording. Tasks appeared oldest first. |
| Labels | pass | The field keeps its "Title:" label. Each button's label still names its task, such as "Done: Buy milk". |
| No JavaScript or frontend build | pass | The template has no scripts, and the page loaded with scripts turned off. The diff adds no dependencies or build files. |
| No outside files | pass | The browser made requests only to the local test servers. |

The developer's `db.sqlite3` had the same checksum before and after the browser checks.

## Test suite and linters

| Command | Result | Baseline |
| --- | --- | --- |
| `uv run python manage.py test` | 12 tests passed | 7 passed |
| `uv run python manage.py check` | No issues | No issues |
| `uv run python manage.py makemigrations --check --dry-run` | No changes detected | No changes detected |
| `git diff --check` | No whitespace errors | Not recorded |

There are no baseline failures. The project has no linter or formatter.

To see whether the tests catch regressions, 13 deliberate faults were added one at a time to a scratch copy. The tests caught 10, including the template listing tasks in reverse order, so the fix for finding F1 from review 1 works. F1 and F2 below cover the three they missed.

## Findings and unchecked items

### Not checked

- **Safari:** the plan asks for AC1 to AC7 to be repeated there. This review only had headless Chrome, so someone needs to check it by hand.
- **Firefox and Edge:** the plan says they aren't in this machine's Applications folder.
- **Windows high contrast mode:** the plan lists this as a risk, not a criterion. It needs a check on Windows.

### Findings

- **F1, for the developer to consider:** two tests in `tasks/tests.py` match only part of the wording. `test_wording_and_field_label` still passed when the button said "Add task now", and `test_empty_list` still passed when the message said "No tasks yet. Add one." The current wording is correct.
- **F2, no action needed:** no test fails if the `done` class is removed from the template. The approved plan leaves visual checks to the browser, where AC5 passed.

The diff has no out-of-scope changes. It follows `AGENTS.md` and the parts of the team skills that the plan says apply.
