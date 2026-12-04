---
name: chapter-accept
description: 'Accept a checked chapter or promote an explicitly approved revision candidate to the registered main manuscript file. Preserve prior versions, verify exact hashes, update project status and actual-written registers, and invalidate dependent checks. Use when the author accepts chapters or asks to adopt an edited or rewritten version.'
argument-hint: '[chapter IDs or candidate files]'
---

# Chapter Acceptance and Revision Promotion

Follow the [version contract](../project-start/workflow.md). Acceptance is an author decision, not a side effect of QA, editing, rewriting, or compilation.

1. Read the active project record and identify chapter IDs, main paths, candidate paths (if any), and current hashes. If there is no project record, offer safe adoption through `project-start`; do not guess which duplicate is canonical.
2. Read the exact proposed text and relevant plan/context. Compare a candidate to its registered base. If either the main or candidate changed since review/approval, stop to resolve that mismatch. Do not overwrite a newer version with a stale candidate.
3. Verify current full-chapter QA. If it is absent/stale, run `manuscript-qa` on the proposed version with the necessary context, in review-only mode. Report blockers; this workflow does not silently rewrite previously existing chapters. If plan/canon changes are needed, complete their approved idea pass first.
4. Obtain explicit author acceptance of the identified version(s). A clear current request to accept those exact versions is sufficient; do not ask twice. QA success or a request merely to inspect a candidate is not consent to promotion.
5. For a candidate, first create the [checkpoint commit](../project-start/workflow.md#checkpoint-commits) of the main file and plan/register files that will change, then preserve the old main file in a unique snapshot path in the configured revision folder. Immediately recheck source and destination against the hashes reviewed above. Copy the approved candidate into the **existing registered main path**, without changing chapter order or silently renaming it. Verify that its SHA-256 equals the approved candidate hash. Keep the candidate and snapshot; do not delete alternatives.
6. For first acceptance of a main draft, no replacement is needed. Preserve an acceptance snapshot so the approved text remains recoverable independently of Git history.
7. Synchronise `Knowledge.md`, `Timeline.md`, `Promises.md`, and relevant object/motif records with actual written changes, without inventing new canon. Verify QA evidence after these updates: transfer candidate QA only when the promoted bytes and all context inputs are unchanged; otherwise recheck affected inputs and the full chapter. Only then record `accepted`, the actual accepted hash, the current QA check, snapshot path, checkpoint commit ID, and the author's decision. The same unchanged text does not need a second author acceptance.
8. Record affected downstream checks, translations, and compiled outputs as stale under the version contract. Recompute the working phase/next action. Do not grant `release-ready`: book-level text gates and release approval remain separate.

If any operation fails, report what was and was not completed, preserve recoverable files, and leave the workflow blocked. Never record successful promotion before the disk contents and metadata agree.
