# Project Workflow and Version Contract

This is the shared contract for project state, chapter acceptance, review gates, and release. Load it when starting/resuming a project or changing manuscript versions or review status. It adds no new prose rules.

## Active project and sources
- `.github/copilot-instructions.md` points to `<outlines>/<book>/Project.md`. If no project is selected, use [project-start](./SKILL.md); do not invent a book during template maintenance.
- The project record holds paths, working state, chapter order, version references, and checks. Planning facts remain in their existing canonical files. Use [project-template.md](./project-template.md) for the record's shape.
- Configured project paths take precedence over default folder names shown in skills, including review reports, revision snapshots, style profiles, translations, and publication output.
- On resuming, read the record, relevant planning level/cards, applicable canon/style, and the manuscript context needed for the task. Verify relevant file hashes before trusting an old check or approval.
- For a manuscript-only reader role, the project manager performs that preparation and supplies only the ordered chapter files/selected versions. The reader does not open project state or planning. Read-only reviewers return actual read scope and findings; the manager records their results against the reviewed versions without inventing checks they did not perform.
- Exclude `99 - Archive/`, revision snapshots, style samples, and candidate files from default context, manuscript searches, continuity baselines, and compilation. Include them only when explicitly needed and label their role.
- A registered **main file** is the current working version, not automatically approved canon. Only an unchanged accepted version counts as accepted. Never choose a main version by modification time, suffix, or an indiscriminate directory glob.

## Chapter lifecycle
| Status | Meaning |
|---|---|
| `planned` | Card exists; no completed prose yet. Main path may not exist. |
| `draft` | Main text exists; full QA is pending or has open findings. |
| `qa-passed` | Full chapter QA passed on the current text and context; author acceptance is still pending. |
| `accepted` | The author accepted this exact main-file hash; planning registers reflect what was actually written. |
| `revising` | The main version needs revision/recheck. Candidates are tracked separately and need not change the main version's status. |
| `release-ready` | Current accepted source passed all required book-level text gates and received explicit release approval. |

QA success never means author acceptance. Finishing a drafting request means checked prose, not publication readiness. An author may accept several clearly identified chapters together.

## Version evidence
- Compute SHA-256 from the actual file bytes with available local tools (PowerShell: `Get-FileHash -LiteralPath <path> -Algorithm SHA256`). Never invent a hash or substitute a timestamp.
- Each check records its scope, date, reviewer, result (`open`, `passed`, `blocked`, `stale`), concise findings, and **input paths with their SHA-256 hashes**. Include target text, relevant preceding context, and the planning/canon/style/rules used. Record the planned scope separately from the scope actually read.
- For multi-chapter checks, freeze the ordered chapter-ID/path list as well as input hashes. Compare both before reuse. Do not hash `Project.md` into a check stored inside that same file; record its relevant order and revision fields instead.
- A check passes only if the required scope was read, no substantial unresolved findings remain, and the exact post-repair text was checked. Partial reading and unavailable files are recorded, never treated as passes.
- Keep current check records concise. Detailed reports are optional unless the selected review workflow requires one. The status record is not a duplicate manuscript or a copy of the planning facts.
- A failed operation or unavailable tool leaves the relevant status open/blocked. Report the failure; do not advance a status because the intended operation seemed straightforward.

## Updating and invalidating state
1. After saving a new chapter, register its main path/order as `draft`. After automatic QA, save the check's actual input fingerprints and result. Set `qa-passed` only for a full successful check.
2. Before changing any existing main text, create a [checkpoint commit](#checkpoint-commits), then preserve the previous file in the configured revisions folder when that edit is authorised. Use a unique chapter/version directory; never overwrite an older snapshot. Do not snapshot every local correction during the initial new-chapter QA loop; the single checkpoint commit before its first repair is enough.
3. A candidate (`*_edited.md`, `*_rewritten.md`, or another explicitly named alternative) is registered separately. It cannot silently replace a main file. Record its source-main hash, candidate hash, and check ID; chat-only proposals are not durable candidates.
4. Use [chapter-accept](../chapter-accept/SKILL.md) to accept main text or promote a candidate. Preserve the former main version first, verify the promoted bytes, synchronise actual-written registers, and verify/recheck QA inputs before recording current acceptance.
5. Any text change invalidates that version's QA, acceptance, and release validity until checked/approved again. Retain historical evidence, but do not present its old hash as approval of the new text. A candidate alone does not invalidate the unchanged accepted main version.
6. Approved plan/canon/style changes increment the relevant project revision and invalidate affected checks. A changed main chapter also invalidates dependent later chapter checks, affected section/book gates, translations based on its old hash, and compiled outputs. Use knowledge, timeline, and promise dependencies to identify impact; if impact is unclear, conservatively mark later checks stale.
7. At resume, review, acceptance, translation, and export, compare recorded inputs to current bytes. This catches manual edits that did not update the record. Unexpected concurrent edits require clarification, not silent replacement or rollback.
8. Update phase, next action, blockers, and invalidations after meaningful work, not just in the final chat response. Metadata maintenance is authorised; it does not authorise changes to earlier prose or confirmed planning.

Rerunning QA on unchanged accepted text does not require accepting the same text again; retain its acceptance evidence. It does require fresh check evidence when relevant context changed. Synchronising actual-written planning registers can itself change QA inputs: finish that synchronisation, then verify/recheck affected inputs before recording a current pass.

## Checkpoint commits
Standing author instruction: before existing project text is edited, its current state is committed, so every change stays visible as a diff and can be restored if needed. This authorises exactly these commits; it does not authorise pushing, amending, or any other Git operation.
- **When:** before an automatic QA repair of a just-drafted chapter (once, committing the draft as written, before the first repair); before any edit or rewrite of an existing manuscript file; before promoting a candidate over a main file; before applying confirmed changes to plan, canon, or style files. Not needed for creating new files, writing candidate files, reports, or status updates in `Project.md`.
- **How:** commit only the files about to change, so unrelated staged or unstaged work is not swept in: `git add -- <paths>`, then `git commit -m "<message>" -- <paths>`. Message: `Checkpoint before <action>: <chapter IDs or files>`, plus any trailer the environment requires. If those files have no uncommitted changes, no new commit is needed; use the current `HEAD` as the checkpoint.
- **If it fails:** when the folder is not a Git repository, the commit fails, or the files cannot be isolated safely, do not edit. Report the blocker.
- **Record:** note the checkpoint commit ID with the snapshot or check record (for example, in the `Decision / snapshot` column), so the pre-edit state is easy to find.
- **Restore:** compare with `git diff <checkpoint> -- <paths>`. Restoring is an explicit author request and is limited to the named files. Never rewrite history or reset the repository.
- Commits supplement hashes and revision snapshots; they do not replace them.

## Review gates
Use the existing skills and editorial roles. These are workflow checkpoints, not a requirement to launch separate agents.

Register the required section scopes from the chosen plan before reviewing them. Missing records are open requirements, not implicit passes. One actual review may satisfy several gates only when their complete scopes and criteria were explicitly checked.

| Gate | Trigger and scope | Acceptance criterion |
|---|---|---|
| Chapter QA | Every new chapter, before the next; again after substantive revision | Five reader checks, necessary context, no unresolved substantial issue; repaired version rechecked. |
| Section review | A planned sequence/part is drafted, before moving beyond it | Development, repetition, pacing, tonal contrast, and local promises work across the whole unit. Use `manuscript-qa`; do not require every chapter to carry every tone. |
| Book development | Complete first draft, before line editing | Read the full ordered manuscript: character arcs, subplots, causality, setup/payoff, ending, pacing, and reader promise. Use `manuscript-qa` in developmental/reader mode; add `chapter-review` when a detailed fix list is needed. |
| Line edit | Structural issues resolved | Voice, rhythm, dialogue, and clarity reviewed across the book without flattening intentional variation; revised chapters receive QA again. |
| Copy edit | Wording stabilised | Grammar, names, facts, terminology, and independent spelling/comma conventions checked by the Copy Editor role. |
| Text proof | Copy edits incorporated | Final source read in order; no unresolved substantive issues, stray work notes, or unreviewed corrections. |
| Publication proof | Compilation/conversion complete | Exact output checked for chapter order, contents, headings, omissions/duplications, layout and format-specific errors. Source approval alone does not pass this gate. |

- Section/book checks are read-only by default. Local automatic repairs remain limited to the just-drafted chapter. Broader fixes need the author's editing approval and, where necessary, the outline idea pass.
- A failed developmental gate blocks polishing as a substitute for repair. A blocked section review pauses dependent drafting. Report the cause and smallest suitable next action.
- After approved revisions, reopen and rerun the affected gates, not every unrelated check. Never keep a green whole-book check when any of its input versions changed.
- Release approval requires all registered chapters to be present in confirmed order, current QA/acceptance evidence, and current passing section/development/line/copy/text-proof gates. Record the author's approval of the exact source versions, then set `release-ready` and release hashes.
- Compilation uses only registered, current `release-ready` main versions. The resulting files need their own publication-proof record before being called ready to publish. Uploading or publishing is a separate explicit author action.

## Suggested project record
Use the linked template. Add only used sections. A new project starts with empty chapter/check tables and open gates, never with fictitious successful reviews.
