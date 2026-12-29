# Step 1: write the spec

Input: the developer's feature brief.
Output: `specs/NNN-feature-name/spec.md`, approved by the developer.

1. Read the project's instructions and inspect the feature as it works today. If the developer supplied a ticket, read it with the project's available tooling and link it in the spec. If you cannot read it and it affects the scope, ask for the relevant details.
2. Ask about decisions that would change what gets built and that the project cannot answer. Suggest a default where useful.
3. Create the next free numbered folder under `specs/`, starting at `001`. Use a short lowercase, hyphenated name. Fill in `.foundry/templates/spec.md`.
4. Describe observable outcomes and behaviour that must still work. Leave implementation choices for the plan unless the developer requires them. Give each acceptance criterion a stable ID such as `AC1` and make it testable. Record assumptions and anything out of scope.
5. Present the criteria, existing behaviour to preserve, assumptions, and open questions. Only after explicit approval, set the spec status to `approved` and record the date. Stop at spec approval. Planning and coding are separate steps.
