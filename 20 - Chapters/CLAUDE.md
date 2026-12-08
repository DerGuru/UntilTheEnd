# Manuscript context

For Beta Reader work, do not load additional context from this entry point. Follow the reader wrapper's manuscript-only boundary; if other instructions reveal spoilers, report contamination instead of claiming a blind read.

For author and editorial work, the root `CLAUDE.md` imports the shared project and Core instructions. Before writing or evaluating prose:

1. Follow the active-project pointer in [project instructions](../.github/copilot-instructions.md). Resolve chapter order and selected main versions from the project record under the [project workflow](../.github/skills/project-start/workflow.md). File naming and the Royal Road title convention are in the [readme](readme.md).
2. Read the existing instruction files in `.github/instructions/` whose `applyTo` covers the target manuscript paths, including the configured style profile and applicable `Story/` and `Characters/` files. Read unscoped references only as needed. In UTE, `Story/style-dna` and `Story/project-specific-writing-rules` apply to the manuscript; add `premise`, `system`, `master-outline`, `sects`, `origins` and the `Characters/` files as the scene requires. They are not imported here, on purpose (see the Beta Reader rule above).
3. Load the relevant chapter/scene cards and preceding manuscript context required by the task, excluding archive, snapshots, style samples, and unselected candidates.
4. Follow the canonical workflow for authorisation, checkpoint commits, version preservation, automatic [chapter QA](../.github/skills/manuscript-qa/SKILL.md), and separate [author acceptance](../.github/skills/chapter-accept/SKILL.md).

Paths in step 2 are repository-relative. Configured project paths take precedence over this default folder. Preserve existing file encoding and line endings when editing.
