# Planning Templates

> Fields are working questions. Remove unused fields, keep entries short. IDs link artefacts; they never appear in the manuscript. Based on the *Novel System* (World · Character · Plot), §12.
>
> ID prefixes: `W` world rule · `C` character · `R` relationship · `A` ability · `F` faction · `L` chain link · `P` promise · `K` knowledge item · `Q` consequence · `I` idea · `D` decision · `O` physical object · `M` motif · `MS` milestone · `S<ch>.<n>` scene
>
> The [question catalog](./questions.md) uses its own question IDs, such as `Q2.C09`. Instantiate them by scope when needed (`Q2.C09@C-01`); do not confuse them with consequence IDs such as `Q-01`. The catalog is for selecting questions, not for creating every register in every project.

## Project Question Index (`Questions.md`)

Keep answers in their canonical artefacts. Preserve existing project answers when adding modules from the catalog.

```text
Active levels and modules / activation reasons:
Catalog revision used:

Question ID / scope (book, character, relationship, object, milestone, scene):
Question:
Core or activated depth / why relevant:
Status: open, answered, deferred, n/a
Answer link / author confirmation / remaining uncertainty:
Depends on / affected artefacts:
If deferred: reason / revisit point / blocked gates:
Origin / last checked:
```

## A. Novel Contract & Bookends (`L0-Bookends.md`)
```text
Title / project ID:
Premise:
Central question:
Protagonist and personal stake:
Opposing force and its own goal:
Thematic tension (value A vs value B):
Reader promise / tone / POV:
Scope (standalone / series; deliberately open questions):
Novel type (genre, subgenre, driver, conventions to serve):

Initial order (how they live, tension already present):
Ending – decisive choice (who, what, cost):
Ending – new order (answered / changed / won / lost):
Ending mirrors initial situation by:
Final image:
```

## Chain Link (`L1-Causal-Chain.md`)
Listed from the ending backwards; numbering follows reading order.
```text
L-ID / anchor (initial order, commitment, re-evaluation, decisive choice, new order, or –):
Statement (event, decision, knowledge, capability, or relationship state):
Required because (which later link needs it):
Caused by (earlier link, rule, character, faction):
Connector to next link: therefore / but / and then (justify)
Reader expectation here vs truth (if a reveal):
Promise IDs set or paid:
```

## Reveal
```text
Reveal ID / what is revealed:
Objective truth:
Clues shown (where):
Alternative interpretation the reader holds (why fair):
Trigger of the insight:
Who knows before, who learns when:
```

## B. World Rule (`Story/world.instructions.md`)
```text
ID / name:
Status (canon, draft, hypothesis, rumour, rejected) / source:
Scope / valid from–until:
Exact statement:
Prerequisites and hard limits:
Costs / traces / recovery:
Exceptions with mechanism:
Social consequences / counter-measures:
Who knows or misunderstands this rule?
Affected characters, scenes, abilities:
```

## C. Character & Relationship (`Characters/<name>.instructions.md`)
```text
Character ID / name / role:
Origin and relevant training:
Current goal / urgency:
Bond / red line (and what could shake it):
Belief / self-image / possible error:
Aspects (strength / burden each):
Own life outside the main plot:
Ability IDs / resources / current condition:
Knowledge / suspicion / false belief, with evidence:
Arc direction (change, confirmation, decay):
Voice (length, rhythm, register, avoids, always does):

Relationship [A] → [B]:
Trust / affection / obligation / dependency / power:
Events that prove it:
Wish towards the other / unspoken conflict:
Last change and cause:
```

## D. Ability
```text
ID / name / owner:
Concrete effect:
Access and learning prerequisites:
Mastery / maximum performance:
Trigger / range / duration / information needed:
Direct costs / risks / recovery:
Limits: hard / conditional / personal / assumed:
Counters / visible traces:
Interactions and possible loops:
Next development step / required preparation:
Scene evidence:
```

## E. Faction & Plan
```text
ID / name / decision makers:
Goal / public justification / internal opposing interests:
Means / access / dependencies:
Current knowledge:
Plan:
Milestones with prerequisites and time needed:
Next concrete action / resources used:
Update trigger:
Counter-measures / abort condition:
Visible traces / reaction to new information:
```

## Sequence (`L4-Sequences.md`)
```text
Sequence ID / beat:
End state (plan first):
Goal / opposition:
Try-fail cycles (attempt → why it fails → escalation):
Outcome:
Breathing room and its function (rule 48):
Promises set / paid:
Chapters:
```

## Milestone Card (`L3-Structure.md`)

Use for a significant plot, relationship, knowledge, or capability change. Link faction milestones to their existing faction entries rather than duplicating their facts.

```text
MS-ID / name / type / related beat or thread:
Entry state:
Exit state and observable evidence of completion:
Required earlier events, knowledge, abilities, relationships (IDs):
Initiating character / goal / choice and reason:
Other serious options:
Why now / what prevents an earlier occurrence:
Immediate price / delayed consequences:
Change in reader expectation or knowledge:
Setups / payoffs (P-IDs):
Sequence / chapter / scene:
Enables or invalidates later milestones and scenes:
Status: proposed, confirmed plan, written, verified
Open question instances:
```

## Recurring Object (`Artifacts.md`, if needed)

Track literal objects separately from motifs. Link to an existing canonical definition if there is one; do not create a second source of truth. A familiar cup need not solve a plot problem.

```text
O-ID / name / one object or object type:
Canonical definition or source link:
Practical use / distinctive physical traits:
Narrative functions (everyday life, character, relationship, clue, plot, atmosphere):
Origin / first on-page introduction:
Owner / current holder / location / condition / effective scene or time:
Relevant limits, maintenance, consumables, duplicates:
Who knows what about it (K-IDs):
Linked motifs (M-IDs) / promises (P-IDs):
Final disposition:
Open question instances:
```

| Scene / time | Planned or written | Holder, location, condition in | Use, handover, or absence | Meaning to character / reader | State out | Linked setup / payoff |
|---|---|---|---|---|---|---|

An appearance needs a purpose; a change needs a cause. Distinguish ownership from possession, and interpretation from physical fact.

## Motif, Ritual, or Echo (`Motifs.md`, if needed)

```text
M-ID / name / kind (sensory detail, gesture, ritual, phrase, place, pattern):
Concrete form / POV and experience it belongs to:
Everyday function apart from symbolism:
Thematic or relationship connection:
First appearance / intended reader recognition:
Linked objects, places, characters (IDs):
Variation / reversal / deliberate absence:
Final variation or closure:
Applicable style limits:
Open question instances:
```

| Scene | Planned or written | Concrete occurrence | Difference from previous occurrence | Meaning / effect | Reason to retain |
|---|---|---|---|---|---|

## Chapter Card (`L5-Chapters.md`)
```text
Chapter ID / file name / sequence / beat:
POV / place / narrated time:
Function in the book:
Entry state → exit state:
Units (per scene-level model):
Knowledge changes (character / reader):
Setups / payoffs (P-IDs):
Milestones / recurring objects / motifs (MS-/O-/M-IDs, if relevant):
Opening approach / ending (hook or resonance):
Tone (ladder step) / target length:
```

## F. Scene Card & Consequences (`L6-Scenes/<chapter>.md`)

This card records planned events and their causes, not a mandatory paragraph order. For the prose pass, the optional [scene drafting guide](../scene-sequel/scene-drafting-guide.md) provides a flexible sequence and a compact writing template.

```text
Scene ID / place / narrated time / POV:
Narrative function:
Goal of POV character / goals of others:
Entry state / relevant rules and information:
Serious options:
Chosen approach and reason:
Feasibility / reliability / effect / risk / cost:
Beat list (action → reaction → result):
Outcome type and causal reason:
Dialogue intents (wants to say / means / leaves unsaid):
Sensory anchor / memory trigger and what it mirrors:
Changed knowledge, relationship, resources, condition:
Object custody, location, condition changes (O-IDs, if relevant):
Milestone completion / motif variation / setup or payoff (linked IDs):
What does the reader learn or suspect?
Open question / link to the next scene:

Consequence ID:
Cause / affected / time of effect:
Duration or resolution condition:
Later scenes that must respect it:
```

## G. Promise & Revision (`Promises.md`, `Decisions.md`)
```text
Promise ID / question, motif, or prepared possibility:
Setup / further hints:
Who knows what, and when?
Planned payoff / actual payoff:
Status: open, paid, deliberately open, removed:

Revision finding:
Type: contradiction, missing reason, open question, craft choice:
Evidence and affected IDs:
Smallest plausible repair:
Follow-up changes:
Author decision / checked on:
```

## Idea (`Ideas.md`)
```text
Idea ID / date / source (author, review, drafting, oracle):
Idea:
Entry level (L0–L6) and why:
Status: draft, in pass (current level), awaiting decision, integrated, rejected (reason)
Per level: L0 … L6 → changes / affected IDs / new questions / conflicts
Drafted chapters affected:
Decision ID:
```

## Decision (`Decisions.md`)
```text
Decision ID / date / level:
Question (Q-ID):
Options considered:
Chosen and reason:
Rejected variants and why:
Affected artefacts:
```
