---
name: chapter-edit
description: 'Work through 40 - WorkingStuff/Improvements.md and fix the target chapters with targeted edits only (keep at least 70 % of sentences, no restructuring), writing *_edited.md copies plus a changelog. Use after chapter-review when the user asks to apply the review findings.'
argument-hint: '[target chapters] [reference chapters, optional]'
disable-model-invocation: true
---

# Chapter Edit (surgical)

Fix the target chapters by working through `40 - WorkingStuff/Improvements.md`, via targeted edits only. No full rewrite, no large restructure.

Resolve all working-file paths through the active project's configured working folder; `40 - WorkingStuff/` is only the default.

## Inputs
Ask for anything missing before starting.
- **Target chapters** (required).
- **Reference chapters** (optional): voice baseline. Default: all chapters before the first target.
- `40 - WorkingStuff/Improvements.md` (required). If it doesn't exist, stop and suggest `/chapter-review` first.

Read from disk: `Core/` rules (already loaded), `Story/` and relevant `Characters/` files, the book's plan in `<outlines>/<book>/` (chapter and scene cards of the targets), reference chapters, target chapters.

In an active project, resolve main versions and reference order through `Project.md` and the [version contract](../project-start/workflow.md). Capture each source-main hash before editing, and first create the [checkpoint commit](../project-start/workflow.md#checkpoint-commits) of the target chapters so the base state of the edit is fixed.

## Priorities (in this order)
1. Writing rules and prose craft (non-negotiable).
2. Plan continuity and required beats (non-negotiable; don't change story facts or sequence). If a fix needs a plan change, don't make it; list it for an idea pass via skill `outline`.
3. `Improvements.md`: all `[CRITICAL]`/`[HIGH]` mandatory, `[MED]` where possible, `[LOW]` only if safe. Apply relevant *Global Patterns* wherever they occur.
4. Voice alignment with the reference chapters and `Story/style-dna`.
5. Polish: clarity, pace, tension, hooks.

## Edit-only constraints
- Keep ≥ 70 % of the original sentences per chapter.
- Don't reorder scenes unless a `[CRITICAL]` continuity/logic problem requires it.
- No new major plot events, characters, or reveals. Don't remove planned beats.
- Prefer local edits: tightening, reshaping a paragraph, short bridging lines, trimming redundancy. If a fix needs more, do the smallest viable restructure.
- Verify before changing: don't "fix" something the chapter already does right.

## Workflow per target chapter
1. Load the chapter and its section in `Improvements.md`. Build an internal fix list (`[CRITICAL]`/`[HIGH]` + applicable Global Patterns).
2. Edit: tighten prose, dramatise pivotal experiences with minimal additions while preserving useful summary or ellipsis, fix logic/continuity with minimal disruption, sharpen scene turns and hooks without adding plot. Action follows `Core/prose-craft` §8 and the action section of `Story/style-dna`: spatial clarity, explicit outcome per beat, immediate reactions where needed to make the turn land. Don't append a recap or an obligatory reflective aftermath (writing rule 42).
3. Compliance sweep: writing rules, planned beats, any unfixed `[CRITICAL]`/`[HIGH]`, voice drift.
4. Run `manuscript-qa` on the complete candidate and necessary context. Repairs stay inside the authorised edit scope; recheck them. Record the candidate's source hash, resulting hash, check evidence, and unresolved findings. This does not replace the main version or grant acceptance.

## Output
- Edited chapters as new files next to the originals: `<original name>_edited.md`. Never overwrite originals or an existing candidate; use an unused versioned suffix if needed. No meta text inside the chapter files.
- Register candidates in the active project record. Adoption uses [chapter-accept](../chapter-accept/SKILL.md), never a silent replacement or a KDP filename heuristic.
- `40 - WorkingStuff/ImplementedImprovements.md`, one section per chapter:

```markdown
## Chapter <n>
- Fixed [CRITICAL]/[HIGH]: …
- Applied Global Patterns: …
- Action upgrades: …
- Continuity fixes: …
- Open / not fixed (with reason): …
- Biggest clarity/pacing win: one sentence
```
