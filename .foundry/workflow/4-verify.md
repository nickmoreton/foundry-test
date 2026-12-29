# Step 4: independently verify the feature

Input: an approved spec, its plan, the current implementation, and a review number.
Output: `verification.md` beside the spec.

1. Use a fresh reviewer context, whether delegated or invoked directly. Read the spec before inspecting code. Read the plan for checks, baseline evidence, and relevant team skills. Establish what is being reviewed using HEAD and the working-tree state where Git is available.
2. Exercise each acceptance criterion and behaviour that must stay the same. Inspect the relevant tests to see whether they would catch a regression. Run the agreed suite and linters. Compare failures with the baseline.
3. Check the diff for regressions, out-of-scope changes, and departures from the applicable team conventions. Apply every explicit criterion as written. For other findings, use realistic project inputs and scenarios. Report speculative edge cases for the developer to consider, rather than sending them into the repair loop. Record findings with a location and evidence where possible.
4. Fill in `.foundry/templates/verification.md`. Record the review number, the candidate reviewed, and an observed `pass`, `fail`, or `not checked` for each criterion. Explain unavailable checks. Report failures and unchecked items first.
5. Write the report only. The builder handles repairs. For a standalone review use the round supplied by the developer, or 1 for an initial review.
