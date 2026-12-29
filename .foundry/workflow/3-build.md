# Step 3: build and obtain independent verification

Input: approved `spec.md` and `plan.md` for the same feature.
Output: code, tests, and the latest independent `verification.md`.

## Build

1. Before application edits, confirm both documents are approved. Pause if approval is missing. Read the project instructions and the team skills listed in the plan. Use those for implementation conventions. This workflow governs approval, review and handoff. Commits require the developer's explicit authorisation.
2. Read the plan's baseline and refresh relevant checks if the workspace changed or the result no longer applies. Keep existing failures visible.
3. Work through unticked tasks in order. For new behaviour or fixes, run a test that fails for the expected reason, make the change, and rerun the test and related checks. Where the plan calls for a manual check, run it and record the result. Tick a task when its checks pass. Run the agreed suite and linters before review.
4. Diagnose failures before making fixes. Never delete, skip, or weaken a check just to make it pass. If a check is wrong, correct it against the spec and explain the change. After three distinct fixes for the same failing check, stop and report the failure and attempted fixes. Report baseline failures separately. Apply the plan step's approval rules if requirements or the approved approach materially change.

## Review and repair

Independent verification is part of the approved build. The developer can also invoke standalone verification. On resume, use the latest round recorded in the plan or report. Reuse a report only when it covers the current candidate. Check the review limit before repairing or requesting another review.

1. Start an independent agent in a fresh context. Give it the workspace, the spec path, the next review number (1 for a new build), and `.foundry/workflow/4-verify.md`. The reviewer reads the plan for skills and baseline evidence. Keep builder verdicts out of the handoff.
2. If delegation is unavailable, pause and give the developer the feature path, review number, and the standalone verify command for a fresh session. Resume after that session produces a report for the current implementation. An existing report covers only the candidate it describes.
3. For an in-scope actionable finding, add a repair task to the plan, fix it test-first where applicable, and get a fresh review. Preserve the round and repair outcome in the plan before the report is replaced. A baseline failure or unavailable check needs a clear disposition. Never mark an unchecked criterion as passed.
4. Count the initial review and follow-ups, including standalone reviews in the same build. Stop after a clean review or when no actionable fix remains. After review three, report remaining findings and pause before further repairs or reviews. The developer can explicitly authorise one more repair and review round at a time. Record each extension in the plan.

## Handoff

Lead with failures and unchecked items, then summarize the result and evidence. Suggest logical commits with the spec folder included. Commit only after the developer authorises it.
