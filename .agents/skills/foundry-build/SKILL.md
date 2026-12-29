---
name: foundry-build
description: Build a feature from its approved plan
argument-hint: "[spec number]"
disable-model-invocation: true
---

Read `.foundry/workflow/3-build.md` from the project root and follow it exactly.

The user may have typed a spec number after the command, such as `001`. If not, use the only feature in `specs/`, or ask which one they mean if there are several.
