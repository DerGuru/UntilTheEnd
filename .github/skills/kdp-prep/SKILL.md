---
name: kdp-prep
description: 'Prepare the finished manuscript for self-publishing on Amazon KDP: assemble chapters in reading order, strip working artefacts, add front and back matter, run a pre-flight checklist, and optionally convert to EPUB/DOCX. Use when the user wants to compile, format, or publish the book.'
argument-hint: '[book] [format: md | epub | docx]'
disable-model-invocation: true
---

# KDP Preparation

## Rules
- Don't state KDP specifications (trim sizes, margins, cover dimensions, file limits) from memory. Check the current requirements on kdp.amazon.com or ask the user.
- Never modify chapter files. Work on a compiled copy.
- Follow the [project/version contract](../project-start/workflow.md). A filename, QA pass, or old compilation is not release approval. Never upload or publish automatically.

## Workflow
1. **Resolve and verify sources:** read the active `Project.md`. Require a confirmed, non-empty chapter manifest, no unresolved version selections/blockers, current passing section/development/line/copy/text-proof gates, and explicit author release approval of the identified versions. Compute actual main-file hashes; verify each matches its acceptance evidence and that every required check's inputs/order remain current. Only after these checks record `release-ready` with the exact approved hashes; existing release hashes must also match before reuse. Stop on missing, duplicate, stale, or unapproved entries. If no record exists, use `project-start` to adopt the book without fabricating prior checks.
2. **Collect** only those registered main files, in manifest order. Candidate suffixes, snapshots, samples, readmes, and archive files are not fallback sources. List the exact order and source versions for confirmation; a clear approval of that list need not be requested twice. For translated editions, require separately approved translation versions and edition-specific editorial gates; source-language approval is insufficient.
3. **Clean** the compiled copy: remove identified working notes and unify chapter headings. Do not silently remove ambiguous narrative content. Resolve substantive corrections in the sources first and reopen the affected gates.
4. **Front/back matter:** title page, copyright page, optional dedication/epigraph, contents, acknowledgements, about the author, and other agreed material.
5. **Pre-flight checklist:**
   - [ ] Names, terms, and spelling convention consistent (grep for variants)
   - [ ] No scene-break markers (writing rule 40), no stray meta text
   - [ ] Chapter numbering continuous, TOC matches
   - [ ] Editorial gates passed on the exact current source versions, not merely claimed from an old chat
   - [ ] Blurb, keywords, categories drafted
   - [ ] Cover in the configured publication folder matches the current KDP requirements
6. **Write** `Manuscript_Final.md` in the configured publication folder (default `50 - KDP/`). Preserve an existing output before an authorised replacement. Record source chapter IDs/hashes, relevant gate IDs, and the actual compiled-file hash in `Project.md`.
7. **Convert** only to requested formats with available tools, using the configured paths. If a converter is missing or fails, report that explicitly; do not mark the requested format complete.
8. **Publication proof:** inspect the actual compiled/converted files for missing or duplicated chapters, contents/headings, stray work text, and format/layout issues. Record output hashes and the result. If the format cannot be inspected, leave this gate open and name the required manual check. `Manuscript_Final.md` is a filename, not proof of publication readiness.
