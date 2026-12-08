# Claude Code entry point

This repository holds the *Until the End* (UTE) novel series: the main series, the *Origins* prequels, and the *TWoW* interlude. The binding instructions stay in `.github/`, shared with GitHub Copilot. This file only imports them and maps their loading mechanisms to Claude Code; do not maintain a second copy of the rules here.

## Binding instructions

@.github/copilot-instructions.md
@.github/instructions/Core/writing-rules.instructions.md
@.github/instructions/Core/prose-craft.instructions.md

Relative links inside an imported file resolve from that file's directory. For example, `skills/project-start/workflow.md` in the project instructions means `.github/skills/project-start/workflow.md`.

The active-project pointer, language, paths, and conventions come from the imported project instructions and the selected project record (currently *Origins 3: Hand and Sky*). Decisions recorded in that `Project.md` (for example the Royal Road draft upload and the push after each chapter acceptance) are binding for that book. Other books have no project record yet; adopt them with `/project-start` when work on them resumes, and do not derive a project from archive material.

## Copilot mechanisms in Claude Code

| Mechanism | Claude Code equivalent |
|---|---|
| Global instructions | The imports above load the project instructions and Core rules. Ignore their YAML frontmatter as prose. |
| Scoped instructions (`applyTo`) | Claude Code does not apply Copilot's scopes automatically. Before planning, drafting, editing, or reviewing, read the existing instruction files in `.github/instructions/` whose `applyTo` matches the target paths, plus task-relevant unscoped references. In UTE this means at least `Story/style-dna` and `Story/project-specific-writing-rules` (both apply to `20 - Chapters/**` and `10 - Outlines/**`), and `premise`, `system`, `master-outline`, `sects`, `origins` and the `Characters/` files as the scene requires. |
| Skills in `.github/skills/` | Thin wrappers in `.claude/skills/` expose `/name`. Read the canonical `SKILL.md` completely and follow its linked references as directed. Manual-only workflows retain `disable-model-invocation: true`. |
| Roles in `.github/agents/` | Wrappers in `.claude/agents/` register `developmental-editor`, `line-editor`, `copy-editor`, and `beta-reader`. Read the canonical role file; tool access is not permission to edit. |
| Project state | For book work, read the active `Project.md`, verify relevant versions, and follow its next action and blockers under `.github/skills/project-start/workflow.md`. |

Load only existing, applicable canon files and report missing required context rather than inventing it. The canon in `Story/` and `Characters/` is written in German; Core rules, skills, and roles are in English; responses to the author are in German unless asked otherwise (see the imported project instructions).

The nested `CLAUDE.md` files in `10 - Outlines/` and `20 - Chapters/` remind you to load scoped context when working there. They deliberately contain no `@` imports, so a delegated Beta Reader that opens chapter files does not pull canon into its context. The rule above also applies to configured paths elsewhere, including translations and publication work. If project paths change, move or adapt the nested entry points; do not assume the default folder names are authoritative.

## Roles and knowledge boundaries

Author and Project Manager are main-session roles. Use editorial subagents only when their separate context is useful or requested. Their canonical role boundaries still apply: suggestions and reports do not authorise manuscript or plan edits.

The main session handles project manifests, hashes, checkpoint commits, author approvals, and status updates on behalf of tool-limited subagents. Supply the selected versions and, for authorised edits, the completed checkpoint evidence. Record only the scope actually read and work actually performed.

### Beta Reader

- Delegate to `beta-reader` with only the ordered selected chapter files, targets, and spoiler-free reading instructions. Do not fork a planning conversation or paste project/canon information.
- Its `omitClaudeMd: true` requires **Claude Code 2.1.271 or later** and applies to a delegated subagent, not `claude --agent beta-reader`. Do not use the main session as a blind reader after it has seen planning.
- The reader may open only its canonical role definition and the supplied manuscript versions. The manager resolves the manifest and maintains status.
- `omitClaudeMd` omits initial user/project/local instructions, not managed policy or necessarily later path-triggered instructions. If planning, canon, style notes, or spoilers enter the reader's context, stop that read and report the contamination. Do not claim a blind read by merely ignoring known spoilers.
- If isolation is unavailable, report the limitation and use a separate clean reading context containing only the selected manuscript and reader role.

## Maintaining the adapters

`.claude/skills/` and `.claude/agents/` are generated from `.github/`. After adding a skill or role, or changing its frontmatter, run from the repository root:

```powershell
python .claude\sync-from-github.py
python -B -m unittest discover -s .claude -p "test_*.py"
```

Change workflow and role bodies only in their canonical `.github/` files. The wrappers read them at use time. If a source is renamed or removed, remove its obsolete generated wrapper explicitly; the generator does not delete files.

The generator needs Python 3.10+ and no third-party packages. It supports the repository's single-line frontmatter fields and quoted inline tool/skill lists, not arbitrary YAML. Keep these entry points generic; add book facts only to the project instructions, project record, and canon. Framework changes originate in the [Writing template](https://github.com/DerGuru/Writing); copy `.github/skills/`, `.github/agents/`, `.github/instructions/Core/` and `.claude/` from there and keep the UTE-specific files (`.github/copilot-instructions.md`, `Story/`, `Characters/`, this file and the nested ones) as they are.
