# Step 2: write the plan

Input: an approved `spec.md`.
Output: an approved `plan.md` beside it.

1. Check that the spec status is `approved`. If approval is missing, pause for it.
2. Inspect the affected code and project instructions. Identify installed team skills that apply and list their paths and applicable conventions in the plan.
3. Run the relevant existing tests and linters before proposing the plan. Record commands and results. Distinguish existing failures, missing setup, and checks that could not run. Surface these limitations before approval.
4. Fill in `.foundry/templates/plan.md`. Order testable tasks and map each criterion and preserved behaviour to a task and a check. Prefer automated checks and explain when a manual check fits. Record the commands and any setup needed. If the project has no test setup, make it the first task.
5. Consider applicable risks such as conflicting edits, lost filters or navigation state, and behaviour that needs the real database or search backend. For CMS changes affecting editors, cover the relevant create, preview, and publish steps.
6. Present the approach, checks, baseline, and risks. Only after explicit approval, set the plan status to `approved` and record the date. Stop at plan approval.

## Changes after approval

Propose exact changes that affect a criterion or materially change the approved approach. Before editing any affected approved document, set its status to `draft` and clear its approval date. If a spec revision changes the approved plan, mark the plan as draft too. Restore each approval and date only when the developer explicitly approves that revision. Pause affected work until then. Record spec changes with the date and reason, and log in-scope repairs in the plan.
