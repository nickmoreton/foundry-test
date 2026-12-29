# Task list styling

Status: approved
Approval date: 2026-12-29
Ticket (optional):

## Problem

Anyone who opens the task list sees a page that looks unfinished. The text field and buttons use browser defaults, the add form runs together on one line, and little separates the form from the list. The page is also bright white on devices set to dark mode.

## What we're building

A clean, neutral look for the task list page. The heading, form and tasks sit in a white card on a pale grey page, with the system font and one blue accent colour. On devices set to dark mode, the page uses a dark version of the same design.

## Acceptance criteria

- **AC1:** When the page opens in light mode, the heading, add form and task list appear in a white card on a pale grey background.
- **AC2:** When the device is set to dark mode, the page, card, text, field and buttons all use dark colours. The page changes with the device setting and has no toggle of its own.
- **AC3:** When the page is shown, the text field and buttons share a consistent style, and "Add task" is the only button filled with the accent colour.
- **AC4:** When someone moves through the page by keyboard, the focused field or button has a clearly visible outline in both modes.
- **AC5:** When a task is done, its title is struck through and in a quieter colour than tasks still to do, in both modes.
- **AC6:** When a blank title is submitted and the page shows an error, the message appears next to the field in an error colour, in both modes.
- **AC7:** When the page is 320px wide, nothing overlaps or scrolls sideways, including with a 200-character title that has no spaces.
- **AC8:** When colours are checked in either mode, text has a contrast of at least 4.5:1 against its background, and field borders and focus outlines have at least 3:1.
- **AC9:** When there are no tasks, "No tasks yet." appears inside the card in the same style as the rest of the page.

## What must stay the same

- Adding a task saves it and returns to the list. A blank title is rejected with "This field is required."
- "Done" and "Undo" switch a task's state and return to the list.
- All wording on the page, and the order of tasks (oldest first).
- The field's label, and the button labels that tell screen reader users which task each button affects.
- The page works without JavaScript, and running the project needs no frontend build.

## Out of scope

- A light and dark toggle on the page
- New content, such as a task count or a different empty message
- Everything in the "Not built yet" section of `README.md`
- Styling for the Django admin or error pages

## Assumptions

- The page needs to work in current versions of Chrome, Edge, Firefox and Safari.
- The exact shades, spacing and corner sizes can be chosen during the build, as long as they meet the criteria above.
- No web fonts, images or other files are loaded from outside the project.

## Open questions

- None

## Changes

None yet.
