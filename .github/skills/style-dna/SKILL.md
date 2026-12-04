---
name: style-dna
description: 'Establish a provisional project style from confirmed creative choices without reference chapters, or calibrate style DNA from approved reference texts. Save project-specific voice, tone, language conventions, and supported fingerprint metrics. Use when asked to bootstrap, create, recalibrate, or update a project style profile.'
argument-hint: '[bootstrap | calibrate] [reference chapters, if available]'
disable-model-invocation: true
---

# Style DNA

Establish or calibrate the project's style DNA. Focus on style mechanics, not plot.

## Inputs
Read the active `Project.md`, confirmed brief, and existing profile first. Select bootstrap when there are no approved references, calibration when there are. Do not silently replace confirmed choices.

For calibration, confirm reference files and use registered reading order, not an unrestricted directory scan. Read `.md` (and `.txt` if explicitly selected). Missing or partial references are a limitation: name them and do not claim a full calibration.

## Bootstrap without reference chapters
1. Start from confirmed project choices: POV, tense, narrator distance/frame, manuscript language, spelling and serial-comma policy, dominant/supporting tones, and provisional voice distinctions. Use existing outline questions for gaps.
2. Propose a lean profile marked `provisional`. Unresolved choices remain open; percentages and fingerprint values without text evidence are uncalibrated, not measurements. Core defaults may be labelled as provisional guides.
3. If the author requests samples, write short non-canonical passages from an approved situation or an explicitly fictional style sandbox. Save only when requested, in the configured style-sample folder. Label them outside the prose as samples; do not add them to chapter order, canon, promises, or QA-approved manuscript versions.
4. Have the author select the intended voice/effects. Record decisions before making the profile binding for drafting. Do not force a stylistic choice from the first generated sample.
5. After real chapters are accepted, offer calibration using those references. It does not run silently or override the chosen voice based on a majority pattern.

## Principle: only project-specific deltas
`Core/writing-rules` and `Core/prose-craft` are always loaded. The style DNA must not repeat them. It records what `Core/prose-craft` §1 asks each project to define, plus every place where this project deviates from the Core defaults. If a measured value contradicts a Core rule, flag it in chat and ask which takes precedence. Never silently override a Core rule.

## Calibration workflow (reference texts)
Bootstrap does not require this section; use it once actual reference texts are available. Both modes use the output rules below.

1. Read the reference texts completely.
2. Analyse: voice and narrator stance, POV and distance, tense, narrative frame, tone and mood, sentence rhythm and paragraphing, diction and register, dialogue and character voices, interiority, action handling, description and senses, transitions, hooks, and chapter endings. Identify dominant and supporting tones with their contrasts; don't impose a generic warm or comic mix. Mark limited tonal coverage in the references rather than inventing a whole-book distribution. Record spelling and serial-comma policy separately.
3. Derive operational, checkable guidance, not vague labels ("medium sentences" → "reference average ~14 words, with variation by scene function"). Distinguish measured tendencies from binding project choices; don't turn an observed pattern into a compulsory beat after every reflection.
4. Measure fingerprint metrics from the text where possible; mark estimates as *(est.)*. Compare against the Core default corridor.
5. Distinguish deliberate variation by POV or structural beat from conflicting conventions. Preserve the project's tonal contrasts rather than flattening them into the majority tone. For genuinely conflicting conventions within the same scope, report the pattern and propose the dominant usage; don't override an explicit project choice.
6. Quote sparingly: max. 1–2 sentences of original text at a time. Prefer paraphrase or clearly marked own examples.

## Output file
Write the configured style-profile file (default `.github/instructions/Story/style-dna.instructions.md`) in English. Update it coherently, preserving confirmed choices and any still-relevant fields unsupported by the new sample. Keep it lean: it is loaded on manuscript turns.

```markdown
---
description: 'Project style DNA: POV, tone mix, voices, terminology, and calibrated fingerprint metrics. Overrides the defaults in Core/prose-craft.'
applyTo: '<manuscript folder>/**, <outlines folder>/**'
---

# Style DNA: <project>
Status: provisional / calibrated; author-approved choices and reference scope:
## 1) Profile (one paragraph)
## 2) POV, Tense, Distance, Narrative Frame (incl. planned POV shifts, retrospective knowledge)
## 3) Tone Distribution (%) and Tone Ladder (dominant/supporting tones, contrasts across the chosen structural beats)
## 4) Rhythm & Paragraphing (only deviations from Core)
## 5) Diction, Genre Vocabulary, Forbidden In-World Words, Spelling Convention and Serial-Comma Policy (specified separately, with project or POV scope)
## 6) Voice Table (per character, incl. evolution stages)
## 7) Interiority & Memory (project specifics, suppression phrases if any)
## 8) Action & Scale Discipline (visible scale of power effects)
## 9) Description & Senses (dominant sense pair per POV)
## 10) Signatures & Motifs (3–8)
## 11) Project Do / Don't (only beyond Core)
## 12) Fingerprint Metrics (table: metric | target | measured | note)
```

Take the actual manuscript and outline paths for `applyTo` from `Project.md`, falling back to *Key Project Files* only when no active project exists. An unused placeholder is not a working scope.

When the applied profile changes, update its status/style revision in the project record and invalidate affected checks under the [project workflow](../project-start/workflow.md). Report actual files read or created, profile status, missing evidence, conflicts, and the real saved path. Do not claim a profile was saved after merely proposing it in chat.
