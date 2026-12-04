---
name: translate
description: 'Literary translation of manuscript chapters (default English to German), idiomatic and true to voice, written to 60 - Translation/. Use when the user asks to translate chapters or the manuscript.'
argument-hint: '[chapters or "all"] [target language, default German]'
disable-model-invocation: true
---

# Literary Translation

Translate as a native-level literary translator. The result must read as if it had been written in the target language.

## Inputs
- **Chapters** (required): accepted main versions from the active `Project.md`, or `all` in its registered order. Verify accepted hashes first under the [version contract](../project-start/workflow.md). Candidates require explicit selection and remain labelled as provisional sources.
- **Target language** (default: German; source = manuscript language).

## Priorities (in this order)
1. Naturalness in the target language: idiomatic, fluent, unobtrusive.
2. Tone, voice, and atmosphere: rhythm, tempo, tension, subtext.
3. Fidelity of meaning at sentence and scene level, not word for word.

## Rules
- Don't translate literally. If a literal rendering sounds unnatural, rephrase.
- Carry metaphors, idioms, and images over functionally: same effect > same words.
- Dialogue must sound like real speech in the target language: no anglicisms, no stiff constructions.
- Keep sentence lengths and rhythm: punch lines stay short, long sentences stay controlled.
- Keep terminology and names consistent across chapters. Take in-world terms from `Story/style-dna` (genre vocabulary). For a new term, keep it at first and make it work in the target language without explanation.
- No explanations, comments, or footnotes. Only the translated text.
- Preserve formatting exactly: paragraphs, headings, lists.

## Silent quality check (don't mention it)
- Remove translationese (German examples: „macht Sinn“, „in 2020“, „er realisiert“).
- Check references, pronouns, tenses, and clarity.
- Read it in your head. If it sounds translated, rephrase until it reads like original prose.

## Output
Use the translation path configured in `Project.md` (default `60 - Translation/`), one file per chapter. Ask before overwriting an existing translation; use language-specific subfolders when several target languages are used.

Record chapter ID, language, actual source hash, target path/hash, and translation status in the project record, not in the translated prose. A changed source makes the translation stale until checked again. Do not silently treat a translation as a source-language release or publish it under the source book's approval.
