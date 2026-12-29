---
name: thermo-nuclear-review
description: Use for a thermo-nuclear or deep branch or PR review, a focused security, correctness or maintainability audit, or test suite optimisation (TNTSo). Includes requests to reduce suite runtime, repeated setup, CPU use or flakiness. Excludes single test failures, production tuning and CI infrastructure alone.
---

# Thermo-nuclear review

Choose by the user's request, not by which files changed. Read the linked
instructions relative to this file and follow them directly. Do not invoke
the specialists through the skill tool.

- General review: run both review passes below on the same diff.
- Bugs, regressions, security or correctness: use the
  [security and correctness review](../thermo-nuclear-security-and-correctness-review/references/security.md).
- Maintainability, abstractions or complexity: use the
  [code quality review](../thermo-nuclear-code-quality-review/SKILL.md).
- Only when asked to assess or optimise the test suite, use
  [test suite optimisation](../thermo-nuclear-test-suite-optimisation/SKILL.md).
  For an audit, report costs and proposed experiments without editing.

For a focused request, run only the requested passes. Reviewing a test
change does not authorise optimisation. Keep reviews read-only. If the user
also requests optimisation, finish reviewing the original diff before editing.

Report each finding once, with its location, impact and suggested fix.
Identify any pass you could not complete. If a linked file is missing,
report the missing path instead of guessing its instructions.
