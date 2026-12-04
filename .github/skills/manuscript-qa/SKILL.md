---
name: manuscript-qa
description: 'Reader-focused manuscript QA as a critical test reader and developmental editor. Use automatically after every newly drafted chapter to review, repair, and recheck it before completion, or when asked for manuscript QA. Assess character credibility and agency, consistent world rules and consequences, fair setup and payoff, and whether scene development earns its length. Standalone QA is report-only unless edits are requested.'
argument-hint: '[manuscript files, chapters, or excerpt]'
---

# Manuscript QA

## Operating modes

- **Automatic chapter completion:** After every chapter the assistant has newly written in full, this review-and-repair cycle is mandatory before the chapter is presented as finished or the next one is begun. This also applies to requests covering several chapters. Local corrections to the new chapter are already authorised; do not ask for permission again.
- **Separate QA request:** An explicitly requested QA remains an assessment unless the user also commissions a revision. Automatic chapter completion grants no blanket permission to change existing chapters.

## Input and working limits

- Review the specified manuscript files, chapters, or the excerpt provided. Read existing files from disk; do not additionally ask for them as pasted text.
- Clarify an unclear selection, version, or reading order before starting. Read the agreed scope in full, in reading order. In the overall verdict, state the scope actually read and any gaps; do not claim a complete review of unread parts.
- Base judgements on the manuscript. The outline, character files, and author knowledge are no evidence of what the text has already conveyed to a reader. In automatic mode, confirmed planning and canon serve as the boundary of permissible changes, not as a substitute for missing preparation in the text. Keep the plan comparison separate from the reader assessment.
- Before turning points, reconstruct what a first-time reader knew at that moment. Later knowledge must not retroactively improve that state.
- Give the evaluation in the chat, in the chat language configured in `.github/copilot-instructions.md` (section Language). Store a report only when the user asks for it. For manuscript changes, the respective operating mode and the limits below apply.
- This pass concentrates on the following five questions. Unlike [chapter-review](../chapter-review/SKILL.md), it does not automatically produce a complete inventory of rule violations, style metrics, or an entry in that skill's improvement report.
- In an active project, the [project workflow](../project-start/workflow.md) applies: read main versions and order from the chapter register. After a project review, record the scope actually read, input files with SHA-256, result, and open points in `Project.md`. This short status record is neither an additional full report nor an author approval. For an independent excerpt, do not invent a book project.
- For a pure chat draft, do not record a file-bound approval or an invented checksum. Only the version actually saved can receive a lasting version record; after saving, verify its content and context.

## Automatic review-and-repair cycle

1. **Review:** Read the complete new chapter against all five questions and the evaluation standards below. Consult earlier manuscript passages on which motivation, knowledge, rules, consequences, or setups depend; in particular, read the connection to the previous chapter. Name missing context instead of assuming preparation.
2. **Repair in a targeted way:** Fix evidenced problems by their impact on the reading experience, with the smallest intervention that addresses the cause. Edit the current chapter file directly; for a pure chat draft, revise the text before output. Before editing a file, read its current state and do not overwrite changes the user has made in the meantime. Preserve scene intent, character voices, POV, manuscript language, successful passages, and the confirmed events and end states. A matter of taste alone does not justify an automatic change; a coherent chapter needs no pro forma correction.
3. **Observe the change limits:** The automatic permission applies only to the chapter just written. If the cause requires a change to earlier chapters, confirmed planning, or canon, name it as an open point and obtain the necessary approval. Plan changes go through the [idea pass](../outline/SKILL.md#idea-pass-change-propagation). Do not invent an action supposedly already shown in order to cover missing preparation.
4. **Recheck:** After each round of corrections, reread the entire revised chapter and check all five questions, affected connections, and compliance with the binding writing rules. Check whether the interventions have created new contradictions or knowledge jumps. Repeat review and repair as long as evidenced problems can sensibly be fixed within the permitted scope; a change counts as done only after this recheck.
5. **Conclude or report open points:** Release the chapter as finished only when the recheck yields no significant unresolved findings. If decisive context or an approval is missing, or further rounds bring no progress, report the open points instead of claiming success. Do not begin a chapter that builds on it. Where there is no finding, a QA with no text changes is a valid result.

## Section and book review

After a planned sequence or part is fully written, and after the complete draft, serve the corresponding review points in the project workflow. Review the whole unit in reading order: character development, subplots, repetitions, pacing, tonal contrasts, and setup/payoff. For the whole book, additionally assess the promise to the reader and the effect of the ending.

These larger reviews are read-only at first. They do not extend the automatic permission to change earlier chapters. Significant findings block the dependent next step; after an approved revision, repeat the affected reviews. Partially read books receive no full book approval.

## Assignment

Read my manuscript as a critical test reader and developmental editor. Assess how well the story meets my most important demands as a reader: characters act from comprehensible motives, their decisions have consequences, and anyone who follows the characters and their world attentively is rewarded for it.

Judge the story by the rules and expectations it establishes itself. A quiet scene, a local conflict, an overpowered protagonist, or an unreasonable decision can work superbly. Justify each of your assessments from the text.

Review the manuscript against these five questions:

### 1. Does this particular character act credibly at this moment?

Take into account what they know, want, fear, and have learned so far. Pay particular attention to decisions where they overlook an obvious option, leave a familiar ability unused, or suddenly hold back. Name the alternative and check whether it was actually open to the character. Pride, habit, loyalty, or a false conviction can also make their behaviour plausible. For a change in behaviour: which experience prepared it, and in which decision does it become visible?

### 2. How strongly do the characters shape the course of events?

At the important turning points, trace whose decision makes a difference. What would plausibly have gone differently had the character acted otherwise? Also look at secondary characters: what do they want themselves, and when does that influence their behaviour towards the protagonist? Consider small, personal consequences as well as large ones. A refused conversation can matter as much to the story as a lost battle.

### 3. Do world rules, abilities, and consequences hold up?

Check which possibilities and limits the text establishes and whether they still apply when they complicate the planned course. Follow important consequences across scenes and chapters. Distinguish here between an established fact, a character's belief, and your own assumption as a reader.

### 4. Is it worth thinking along attentively?

For revelations and turns, first reconstruct what an attentive first-time reader could know, suspect, or misunderstand immediately beforehand. Which earlier details gain new meaning through the resolution? I am especially interested in whether the reader can make a connection themselves. If they see the solution a moment before the character does, that may be exactly the intended effect. Likewise check whether an emotional realisation was prepared: what has the reader experienced that lets them understand or feel what this moment means for the character?

### 5. Does a scene's development earn its length?

Pay particular attention to fights, discussions, training, and inner monologues. What changes over the course of it in terms of options, knowledge, a relationship, or emotional experience? If a passage drags, mark as precisely as possible from which moment you, as a reader, are already waiting for the next step in the development. For a successful longer passage, explain just as concretely what keeps you engaged.

## Evaluation

For a separate QA request, give the evaluation below. In automatic mode the same standards apply; a short QA status is sufficient at the end, with the scope read, significant corrections, result of the recheck, and any open points. Significant open findings still need a textual citation and their concrete impact; name at most three prioritised next steps.

- Begin with a short overall verdict. Where did the story have your trust, and where did you begin to doubt as a reader?
- Rank the most important findings by their impact on the reading experience. For each finding, give the chapter or scene, a short textual citation, the expectation built up beforehand, and the concrete effect. Draw on the strongest plausible explanation from the manuscript before diagnosing a contradiction.
- Distinguish between a contradiction, a plausible but too weakly conveyed motivation, and a matter of personal taste. When uncertain, say which information is missing for the judgement. If you only have an excerpt, flag questions that a later chapter might answer.
- For a significant problem, propose the smallest targeted intervention that addresses the cause and preserves the scene's intent. In doing so, also check whether an earlier action or an existing detail could provide the necessary preparation.
- Also name the strongest successful passages. For each, show which concrete decision in the text creates its effect and what should be preserved in a revision.
- Close with at most three prioritised revision steps. Do without a minimum number of criticisms, blanket praise, and general writing tips.
