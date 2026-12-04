---
name: chapter-review
description: 'Find every improvement opportunity in target chapters and record it in a deduplicated, severity-ranked report (40 - WorkingStuff/Improvements.md). Bundles writing-rules compliance, prose-craft style checklist, fingerprint metrics, SOLID scene check, continuity, and voice drift against reference chapters. Use when asked to review, audit, critique, or diagnose chapters, or to build a fix list before editing. Report only; never edits the manuscript.'
argument-hint: '[target chapters] [reference chapters, optional] [action reference chapters, optional]'
---

# Chapter Review

Produce an improvement report for the target chapters. Do not rewrite or edit the chapters.

`40 - WorkingStuff/` is the default report location; use the active project's configured working folder when different.

## Inputs
Ask for anything missing before starting.
- **Target chapters** (required), e.g. `33–41` or a list of files in the manuscript folder.
- **Reference chapters** (optional): voice and quality baseline. Default: all chapters before the first target.
- **Action reference chapters** (optional): baseline for action scenes, if the project separates them.

Read from disk, never ask the user to paste:
- The active `Project.md` and [version contract](../project-start/workflow.md): select registered main versions and reading order; explicitly named candidates remain separate. Do not include revision snapshots or archive material as default references.
- `Core/writing-rules` and `Core/prose-craft` (highest authority; already loaded as instructions).
- `Story/` files (style DNA, world) and relevant `Characters/` files.
- The book's plan in `<outlines>/<book>/` (plot/beat authority): `Decisions.md` for the chosen structure skills, `L5-Chapters.md` and `L6-Scenes/` for the target chapters, `Promises.md`, `Knowledge.md`, `Timeline.md`.
- Reference chapters, then target chapters. If you cannot read all reference chapters, prefer the ones closest to the targets and later parts.

## Workflow
1. **Reference DNA (internal).** Build a non-action and, if applicable, an action profile from the reference chapters: rhythm, diction, dialogue cadence, interiority, exposition handling, hook style. Compare against `Story/style-dna` fingerprint metrics where they exist, otherwise the default corridor in `Core/prose-craft` §13.
2. **Inventory per target chapter.** Check against:
   - Writing rules (show vs tell, chronology, consequences, character intelligence, pacing ratio, style rules 33–51).
   - `Core/prose-craft` §12 style checklist.
   - Skill `solid-checklist` for each scene.
   - The scene-level and book-level structure skills recorded in `Decisions.md` (default `scene-sequel`, `seven-point-structure`), and deviations from the chapter and scene cards. A deviation is a finding; recommend either revising the chapter or an idea pass via skill `outline`.
   - Continuity and "second glance" logic vs the plan and earlier chapters: timeline, injuries, knowledge (rule 44), locations, capabilities, witnesses, organisational response.
   - Voice/tone drift, dialogue (exposition, subtext, voice table), prose (redundancy, vague verbs, filler, unclear pronouns, sensory thinness), stakes and hooks, setup/payoff gaps.
3. **Make every issue actionable:** problem, why it hurts, concrete fix strategy. Anchor it: chapter + first/last words of the paragraph, or a quote of max. 12 words.
4. **Classify** each finding as *Contradiction*, *Missing reason*, *Open question*, or *Craft choice*. Never report taste as a continuity error.
5. **Severity:** `[CRITICAL]` breaks rules/continuity or damages comprehension · `[HIGH]` major quality or tension killer · `[MED]` meaningful, not fatal · `[LOW]` polish.
6. **Deduplicate.** A systemic problem across chapters goes once under *Global Patterns* and is referenced from each chapter. If `Improvements.md` already exists, edit it in place: an issue with the same cause and fix intent already exists, even if phrased differently. Add stronger evidence to the existing entry instead of creating a duplicate.

## Output: `40 - WorkingStuff/Improvements.md`

```markdown
# Improvements (Chapters <range>)

## Global Patterns (Recurring Issues)
- **Pattern:** …
- **Why it hurts:** …
- **Fix playbook:** specific, repeatable steps

## Chapter-by-Chapter Findings
### Chapter <n>
#### Rule Compliance
- [SEVERITY] (Type) Issue — Anchor — Fix
#### Voice / Tone Drift
#### Structure & Pacing
#### Action (if present)
#### Continuity & Second Glance
#### Dialogue & Character
#### Prose / Clarity
#### Hooks & Payoffs
#### SOLID Score (S/O/L/I/D, sum /10)
#### Quick Wins

## Fingerprint Check
| Metric | Target | Measured / estimated | Deviation |

## Cross-Chapter Opportunities (Setups / Payoffs)

## Checklist for the Rewrite Pass
```

Record reviewed scope, actual input hashes, report reference, and open findings in the active project record. Do not mark unrelated QA, copy-edit, or book gates passed; this report only establishes the checks actually performed. Stop without editing the manuscript and summarise the top findings in chat.
