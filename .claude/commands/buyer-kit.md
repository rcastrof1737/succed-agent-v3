---
description: "Pick the right buyer skill for the question and the engine tool that does its numbers"
argument-hint: "<question or document>"
---

For $ARGUMENTS, choose the matching skill from `docs/buyer-kit/README.md` (42 skills by layer) and load it.
- Call `connectors_for <skill>` to see which agent owns it, which engine tools compute its figures, which connectors bring the data and the guardrail for each.
- Let the engine tool compute; explain its output with breakdown and warnings.
