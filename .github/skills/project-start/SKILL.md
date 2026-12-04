---
name: project-start
description: 'Set up a new fiction project from this template, or safely adopt an existing book. Confirm project paths and basic choices, create the persistent project record, initialise the ending-first outline, and establish a provisional style without requiring reference chapters. Use when starting or initialising a writing project.'
argument-hint: '[book ID or working title]'
---

# Project Start

Set up the working environment, not the novel on the author's behalf. Use the existing [outline](../outline/SKILL.md) and its question catalog; do not create a second questionnaire.

## Workflow
1. Inspect the active-project pointer in `.github/copilot-instructions.md`, existing project records, manuscripts, and plans. Ignore `99 - Archive/` unless the author explicitly selects an archived source. Never reset an existing project or infer approval from a file's presence.
2. Confirm a stable book ID, working title, fiction type/genre, intended reader, approximate scope, manuscript language, and actual paths. Start with one book per repository copy. Resolve ambiguous project selection before writing. Keep unanswered creative choices open.
3. Use the defaults in *Key Project Files*, unless the author chooses otherwise. Show the proposed paths and files before creation. For multiple books, require non-overlapping manuscript, working, publication, translation, and project-canon scopes.
4. After confirmation, create `<outlines>/<book>/Project.md` from [project-template.md](./project-template.md). Record paths, current phase, next action, and blockers. Add its repository-relative path as the active-project pointer in `.github/copilot-instructions.md`; update project context and language only with confirmed information.
5. Start outline L0: initial situation, ending, reader promise, POV, tense, and tone. Initialise the selected question modules, decisions, and idea inbox through the outline workflow. Create further planning files only as needed. Project facts belong in their canonical planning files, not in a duplicate brief inside the project record.
6. As part of the confirmed setup, record a lean **provisional** style profile from the author's choices; the bootstrap section of [style-dna](../style-dna/SKILL.md) is reference guidance for its fields. Do not silently invoke that manual-only skill: full calibration and optional non-canonical samples require its explicit request. Record unresolved style choices as questions. No invented measurements or compulsory reference chapters.
7. Explain the [project workflow](./workflow.md): chapter QA is automatic, acceptance is an author decision, and only registered main versions can become release sources. Finish with the active record, confirmed choices, unresolved items, and next outline step.

## Adopting an existing manuscript
- Inventory actual chapters and candidate revisions with the author; confirm intended order and main paths. Do not select the newest filename or timestamp automatically.
- Register existing text as `draft` or `revising` with unverified checks. Never backfill passing QA, acceptance, or release hashes without evidence.
- Preserve existing plans and answers. Map them to the workflow instead of replacing them with empty templates.
- A repository cleanup or template update does not itself start a book, generate style samples, or run a manuscript pilot.
