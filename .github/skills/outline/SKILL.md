---
name: outline
description: 'Iterative novel planning from initial situation and ending down to draft-ready scene cards: ending first, backward causal planning, a living question catalog, dynamic choice of structure skills by novel type, and propagation of every new idea through all planning levels. Use when the user wants to develop a concept, plan or revise a book, part, chapter, or scene, integrate a new idea or change into the plan, or check whether the plan is ready for drafting.'
argument-hint: '[level L0–L6 | idea: <text> | status] [book]'
---

# Outline (iterative planning)

**Goal:** a plan so complete that drafting from it alone yields the same book every time: same events, order, choices, reasons, knowledge states, and ending. Only sentence-level prose may differ.

## Principles
1. **Coarse to fine.** Seven levels, L0 to L6. Each level refines the one above and never silently contradicts it.
2. **Ending first.** Fix the initial situation, then the ending. Then plan backwards: every element of the ending needs causes the book shows on-page.
3. **Inevitable but surprising.** Read forwards, the ending follows from the start; every link is *therefore* or *but*, never *and then*. On first reading, the reader expects something else, for fair reasons.
4. **Backwards within every level.** Plan each unit (book, sequence, chapter, scene) from its end state back to its start, then verify forwards.
5. **Questions drive the plan.** [questions.md](./questions.md) is a modular, author-facing catalog: core questions per level, optional depth, and genre-specific modules. Load only the relevant sections, not the entire library on every turn.
6. **The author decides canon.** Everything the agent proposes has status *Draft* until the author confirms it. Ideas, options, and oracle results stay proposals.
7. **Lowest sufficient tier.** *Compact* (one book, small cast), *Standard* (several POVs and interests: plus knowledge, relationships, factions, timeline), *Extended* (series, complex magic, time jumps: plus ability dependencies, historical states, rule versions). Plan the world only as far as the story needs it, but consistently.
8. **Invisible system.** IDs, tables, and mechanics never appear in the manuscript.

## Files
At project start or resume, use the active record and [project workflow](../project-start/workflow.md). If none exists for the requested book, initialise it through `project-start` without replacing existing planning.

Plan artefacts live in `<outlines>/<book>/` (folder from *Key Project Files* in `.github/copilot-instructions.md`). Canon needed while drafting lives in instructions: world rules, abilities, and factions in `.github/instructions/Story/`, characters in `.github/instructions/Characters/`. Each fact has one source of truth; plan files reference IDs instead of copying.

| File | Content | Level |
|---|---|---|
| `Project.md` | Active paths, phase, next action, chapter manifest, checks and version/release state | all |
| `Questions.md` | Project copy of the catalog with status and answer links | all |
| `Decisions.md` | Decisions with reasons and rejected variants, incl. structure choice | all |
| `Ideas.md` | Idea inbox and propagation status per level | all |
| `L0-Bookends.md` | Novel contract, novel type, initial situation, ending | L0 |
| `L1-Causal-Chain.md` | Backward chain, five anchors, reveal design | L1 |
| `Story/` · `Characters/` | World rules, abilities, factions, characters (instructions) | L2 |
| `L3-Structure.md` | Chosen structure skills, beat mapping, three developments | L3 |
| `L4-Sequences.md` | Sequences per beat with try-fail cycles | L4 |
| `L5-Chapters.md` | Chapter cards | L5 |
| `L6-Scenes/<chapter>.md` | Scene cards | L6 |
| `Promises.md` | Setup/payoff register | L1–L6 |
| `Knowledge.md` | Who knows, suspects, or wrongly believes what, from when | L2–L6 |
| `Timeline.md` | Narrated time, faction milestones, consequences ledger | L4–L6 |
| `Artifacts.md` (if needed) | Recurring physical objects: identity, custody, location, condition, appearances | L2–L6 |
| `Motifs.md` (if needed) | Motifs, rituals, gestures, and echoes: variations and meaning across appearances | L2–L6 |

Templates for artefacts and register entries: [templates.md](./templates.md). Create files only when a level needs them. Milestone cards live in `L3-Structure.md`; sequences and scenes reference them. Keep physical continuity, thematic recurrence, and setup/payoff promises distinct but cross-linked.

## Levels
At every level: answer the applicable questions, propose options where meaningful (2–3), and write the artefact after confirmation. Check all ● core questions and activated plot-relevant ○ questions for the current scope. Record justified `n/a` answers. Deferrals require a reason, a revisit point, and the gates they block; they may allow provisional exploration but not draft readiness if events, order, choices, knowledge, or outcomes remain undecided.

### L0 – Bookends
- **Novel contract** (template A): premise, central question, personal stake, thematic tension (two serious values, not a verdict), reader promise, POV and tone, scope.
- **Novel type:** genre, subgenre, reader expectations, driver (conflict, discovery, relationship, contrast), POV count, standalone or series. This decides the structure at L3.
- **Initial situation:** the order at the start and the tension already inside it.
- **Ending:** decisive choice and who makes it, new order, what is answered, changed, won, and lost, final image. The ending answers or mirrors the initial situation.
- **Gate:** the ending answers the central question, the thematic tension is decided by an action (not a statement), and the ending costs the protagonist something.

### L1 – Backward causal chain
- Start at the ending and ask repeatedly: *What must be true immediately before this, so that it follows?* Record each answer as a link (event, decision, knowledge, capability, relationship state) until you reach the initial situation.
- Mark the five anchors: initial order → commitment (why can't the character avoid it now?) → re-evaluation → decisive choice → new order.
- Enter every decisive element of the ending (key, capability, knowledge, relationship) in `Promises.md` with its planned setup.
- **Surprise design** for the ending and every major reveal: objective truth, clues shown, the alternative interpretation the reader plausibly holds, the trigger of the insight. The true answer must fit all information given before. No POV character may withhold what they would naturally think or use.
- **Forward read:** tell the chain from start to end with *therefore* and *but*. Each *and then* is either a deliberate quiet link (relationship, theme) or a gap.
- **Gate:** no link relies on a coincidence that helps the protagonist; bypassing an obvious feasible option needs a reason grounded in the current situation that the reader can infer (writing rules 22–25); every ending element has a setup.

### L2 – Foundations
Derived from the chain: only what the chain needs, then consistent.
- World rules with consequence check (template B), abilities (D), factions and plans (E), characters and directed relationships (C), knowledge per character in `Knowledge.md`.
- Where relevant, plan recurring objects and motifs using question modules Q2.O and Q2.M. Give each appearance a scene function; track physical state separately from emotional meaning. An ordinary object need not become a plot device.
- **Decision check** for every key choice in the chain: at least two serious options, checked for knowledge, feasibility, expectation, price, bond, and state. Result in one sentence: *She chooses X because she knows Y and weighs Z higher than A.* If that needs a motivation invented on the spot, change the preparation.
- Add a one-line voice entry per main character to *Character Voice* in `.github/copilot-instructions.md`.
- **Gate:** every link is grounded in a rule, character, or faction; no rule exists only to help at one moment; every opposing force has its own goal, means, knowledge, and next step.

### L3 – Structure
- Choose structure skills (see below) from the novel type. Record choice and reason in `Decisions.md`.
- Map the chain onto the beats, planning backwards as the structure skill describes. The chain is the content; the structure is the placement. For an empty beat, either add a link (idea pass from L1) or accept the gap with a reason.
- Per beat, plan three developments: outer events, character and relationship, reader knowledge. Land subplot beats on main-plot beats. Assign the tone ladder step per beat (`Story/style-dna`).
- For significant milestones, use Q3.M and the milestone card: entry state, prerequisites, initiating choice, observable exit state, and downstream dependencies. A beat label alone does not establish that the milestone happened.
- **Gate:** the structure skill's checklist passes; the stakes check holds at every turn.

### L4 – Sequences
- Expand each beat into a sequence: goal, opposition, try-fail cycles, outcome, end state. Plan each from its end state backwards.
- `Timeline.md`: narrated time, travel, healing, deadlines, and faction milestones that advance only through actions.
- Place breathing room deliberately; each slice-of-life passage names its function (writing rule 48).
- **Gate:** sequence end states chain without gaps; no similar conflicts pile up without contrast.

### L5 – Chapters
- Chapter cards (template): POV, place, time, sequence reference, entry → exit state (writing rule 43), units per the scene-level structure skill, knowledge changes, setups and payoffs, tone, target length. Naming below.
- **Gate:** each chapter changes something for a character or the reader; sequence pacing is checked against the default event:reflection target ≥ 2:1, with deliberate departures justified; every promise has a planned payoff or is deliberately open; decisive prerequisites have on-page preparation, while transitions preserve necessary choices and consequences (writing rules 9, 14, 44).

### L6 – Scenes
- Scene cards (template F): participants with goals and knowledge, options and reason for the choice, beat list, outcome type, dialogue intents with subtext (intent and what stays unsaid, no finished lines), sensory anchor, memory trigger and what it mirrors, exit state, consequence entries.
- Link milestone, object, motif, and promise IDs where applicable. Specify object handovers and condition changes, and what each recurrence adds; do not copy the full registers into each card.
- **Gate – draft readiness:** run a *blind retell*. A fresh subagent reads only the plan files for this chapter (no manuscript, no conversation) and retells the chapter in sequence. Wherever its retelling could reasonably differ in events, order, choices, or reasons, the card is underspecified. Tighten it and retell again.

## Choosing structure skills
Structure skills are skills in `.github/skills/` whose description starts with `Structure –`. List them, read their *Fits* section, and propose a combination:
- exactly one **book level** skeleton
- optional **thread** layer for books with several open threads
- optional **genre** overlays on top of the skeleton
- exactly one **scene level** model for L5–L6

| Skill | Layer | Fits |
|---|---|---|
| `seven-point-structure` | book | Plot-driven, genre-flexible, lean skeleton; native ending-first |
| `save-the-cat` | book | Commercial fiction with a strong flaw-to-change arc |
| `heros-journey` | book | Quest, adventure, fantasy, coming of age |
| `kishotenketsu` | book | Literary, cozy, slice of life, episodic; low external conflict |
| `mice-quotient` | thread | Several threads; decides where the book starts and ends |
| `mystery-overlay` | genre | Crime, mystery, any fair-play puzzle |
| `romance-overlay` | genre | Romance plot or strong love subplot |
| `scene-sequel` | scene | Default scene-level model |

Ask the author to choose; record it as answer to Q3.01–Q3.04. New structure skills are picked up automatically if they use the description prefix. Changing the structure later is an idea pass entering at L3.

## Idea pass (change propagation)
A new idea, a changed answer, or a finding from drafting or review is never patched into a single file.
1. **Record** it in `Ideas.md` (template): idea, source, status *Draft*.
2. **Find the entry level:** the highest level it touches. If it changes the ending, central question, or thematic tension, enter at L0.
3. **Cascade down:** run it through every level from the entry level to L6, in order. At each level, list what changes, which links, beats, cards, IDs, and promises are affected, which contradictions arise (type: *contradiction*, *missing reason*, *open question*, *craft choice*), and which new questions open (add them to `Questions.md`). Repair locally first: earlier setup, clearer information, different approach, adjusted consequence. New world rules are the most invasive repair.
4. **Check upwards:** if a lower level shows that a higher one must change, restart the cascade from that level.
5. **Present the full impact** to the author: affected files and IDs, already drafted chapters, and the open decisions. Apply only after confirmation, first committing the current state of the plan, canon, and style files to be changed (a [checkpoint commit](../project-start/workflow.md#checkpoint-commits)); then log in `Decisions.md`, advance the plan revision in `Project.md`, mark affected drafted chapters for revision, and invalidate dependent QA, book gates, translations, and exports under the project workflow.
6. **Close:** an idea is *Integrated* only when every level is done. Rejected ideas stay in `Ideas.md` with the reason, so they are not proposed again.

## Question catalog
- Use the navigation in [questions.md](./questions.md) to select the current level and relevant modules. L0–L6 follow the planning levels; G adds genre questions, S series questions, X research and representation, P planning maintenance, and R validation. These are not additional mandatory planning levels.
- At project start, initialise `<book>/Questions.md` with the selected modules, core questions, and relevant depth questions. Do not copy the entire library by default or replace an existing project's answers. If a full copy already exists, preserve its IDs, statuses, and answer links while adding newly relevant questions.
- Ask small, related batches. Resolve bookends before detailed object inventories or scene logistics. Do not require a biography for every passer-by or every genre module for every book.
- Instance repeatable questions by scope, e.g. `Q2.C09@C-01`, `Q2.O31@O-03`, or `Q6.12@S03.02`. The catalog ID stays stable; each applicable instance needs its own status.
- Status per instance: `open` · `answered → <file#ID>` · `deferred (reason; revisit point; blocked gates)` · `n/a (reason)`. Answers live in the artefacts, with confirmation and uncertainty recorded; the question index only links.
- Add questions when an idea pass, a finding, or drafting exposes a gap: next unused ID in the relevant prefix, with origin and date. Never renumber or reuse existing IDs. Check for the same decision intent before adding a duplicate; propose generally useful additions back to the master catalog.
- Reopen affected answers during idea passes and record unaffected levels as checked. An idea is not integrated while a dependent question or card still uses an obsolete answer.

## Drafting from the plan
- Draft a chapter only after its L6 gate passed. Draft from the chapter's cards, the canon files, and the previous chapter.
- For prose staging, consult the optional [scene drafting guide](../scene-sequel/scene-drafting-guide.md) when useful: first impression, spatial and social orientation, action and reaction, change, exit. These are adaptable presentation functions, not additional plot beats, fixed paragraphs, or a new gate.
- If the draft wants to deviate (a character finds a better option), stop and decide: adapt the plan through an idea pass, or keep to the card. Never let manuscript and plan drift apart silently.
- Before completing each newly drafted chapter or moving on to the next, run [manuscript-qa](../manuscript-qa/SKILL.md) in automatic review-and-repair mode. Repair the new chapter within the approved plan, reread and recheck it; unresolved blocking findings prevent completion. This applies to every chapter in a batch.
- Persist the chapter's main path, order, QA evidence, and next action in `Project.md`. At a completed planned sequence/part, run the section review; at a complete draft, run the book-development gate before polishing. Use the shared workflow's scopes and approval limits.
- QA does not accept the chapter. Use [chapter-accept](../chapter-accept/SKILL.md) after author approval to synchronise `Knowledge.md`, `Timeline.md`, `Promises.md`, and affected object/motif entries with what was actually written. Preserve the distinction between planned and written appearances.

## Chapter file naming
`<Part>-<Beat>-<NN>-<Title>.md` in the manuscript folder. Part and beat IDs come from the book-level structure skill (section *ID scheme*). Zero-pad where needed so lexical order equals reading order.

## Working mode
- One level at a time unless asked otherwise. Never skip a gate silently; a skipped gate is recorded as a deferral in `Questions.md`.
- Name the files used and why. Mark missing information instead of inventing it.
- Keep canon, draft, character knowledge, error, and reader knowledge apart.
- `status`: read and update `Project.md`; report the active phase, chapter/version and check state, next action, blockers, plus per-level gate state, open core and activated blocking questions, deferrals with revisit points, and ideas in flight. Do not rely on chat memory for persisted progress.
