---
name: chapter-rewrite
description: 'Mastering rewrite: bring target chapters fully up to the voice and quality of reference chapters without changing plot or beats. Extracts reference DNA, diagnoses each target chapter, delivers a complete trimmed version and a final check. Use when the user asks for a full rewrite or mastering pass rather than surgical edits.'
argument-hint: '[target chapters] [reference chapters] [action reference chapters, optional]'
disable-model-invocation: true
---

# Chapter Rewrite (mastering)

Work like a mastering engineer: same voice, same quality as the reference, no plot demolition.

## Authorities
1. `Core/writing-rules` and `Core/prose-craft` (always).
2. The book's plan in `<outlines>/<book>/` (chapter and scene cards): plot and beats are fixed.
3. `Story/style-dna` and the reference chapters: target style and quality bar.

## Inputs
Resolve main versions, order, and current hashes through the active `Project.md` and [version contract](../project-start/workflow.md). Explicitly selected alternatives remain candidates, not canon. Before rewriting, create the [checkpoint commit](../project-start/workflow.md#checkpoint-commits) of the target chapters so the base state is fixed.

Ask for anything missing before starting.
- **Target chapters** (required).
- **Reference chapters** (required): A-quality voice baseline.
- **Action reference chapters** (optional).

## Goal
Raise the target chapters to reference level:
- match voice, tone, rhythm, and linguistic signature
- enforce the writing rules: dramatise pivotal experiences while preserving useful summary and transitions
- tighten pacing, raise clarity, cut drag
- repair contradictions, logic gaps, and second-glance consequences
- leave plot and beats unchanged (only execution improves)

## Steps
1. **Reference DNA** (`### Reference DNA`)
   - Style DNA, max. 12 points, split into action and non-action scenes: sentence length/rhythm, POV closeness and thought handling, dialogue style, imagery, hardness/humour, typical patterns.
   - Quality DNA, max. 12 points: what the reference does well per the writing rules (clarity, scene logic, consequences, tempo).
2. **Diagnosis** per target chapter (`### Diagnosis`): every quality problem and every style/tone deviation, each with a mini quote (max. 12 words) and severity *critical / medium / minor*.
3. **Trimmed version** (`### Trimmed Version`): complete rewrite that
   - satisfies the writing rules and the style DNA
   - keeps plot and beats identical
   - builds scenes per the scene-level structure skill recorded in `Decisions.md` (default `scene-sequel`) and matches the scene cards
   - handles action per `Core/prose-craft` §8 and `Story/style-dna`
   - fixes everything in the diagnosis
4. **Check** per chapter (`### Check`), one sentence each: writing rules met / not met · style matches / doesn't · tempo tighter / same / slower · hook that pulls into the next chapter.
5. Run `manuscript-qa` on the full rewritten text with relevant context; repair within the requested rewrite scope and recheck. Retain justified endings with emotional resonance, not only cliffhangers. Report unresolved blockers rather than claiming a finished rewrite.

## Output format
Per target chapter:

```markdown
## <chapter name / ID>
### Diagnosis
### Trimmed Version
### Check
```

Output in chat. Write to disk only if the user asks; then use `<original name>_rewritten.md` (or an unused versioned suffix), never overwrite the original or another candidate. Register saved candidates with base-main hash, candidate hash, and check evidence in `Project.md`. A chat-only rewrite has no durable file approval.

Promotion to the registered main version requires [chapter-accept](../chapter-accept/SKILL.md). A successful rewrite check is not author acceptance.
