---
name: my-skill
description: Describe what this skill does and the exact situations where Codex should use it. Include trigger phrases, file types, tools, or workflows that should activate this skill.
---

# My Skill

Use this skill when the user needs help with the workflow described in the frontmatter.

## Workflow

1. Inspect the user request and relevant local files.
2. Load only the references or assets needed for the task.
3. Run scripts from `scripts/` when deterministic output is required.
4. Verify the result before reporting completion.

## Resources

- `scripts/`: executable helpers for repeatable operations.
- `references/`: detailed documentation to read only when needed.
- `assets/`: templates, images, examples, or other reusable files.

## Output

Summarize what changed, what was verified, and any remaining manual steps.
