# Until the End — novel project

XianXia / cultivation fantasy series about an immortal woman who only wants to die. The repository holds the main series (*Until the End*, 7 books), the *Origins* prequels, and the *TWoW* interlude, built on the [Writing template](https://github.com/DerGuru/Writing): plan from the ending backwards, write from approved scene cards, check and specifically improve every new chapter, then revise the whole book.

## Working on a book
1. In a new chat, read the active project record referenced in the [project instructions](.github/copilot-instructions.md) (currently *Origins 3: Hand and Sky*).
2. To resume another book, adopt it with `/project-start <book>`; existing plans and chapters are registered, not replaced.
3. Plan or change plans with `/outline` (idea passes propagate through every level).
4. Chapters are written from the plan. QA, local repair, and recheck follow automatically before the next chapter.
5. Use `/chapter-accept <chapter or candidate>` to accept a checked version. QA alone is not author approval.
6. Go through section and book reviews, line editing, copy editing, and proofreading. Only then approve the exact source versions and compile them with `/kdp-prep`; the output format is checked once more.

New customizations may only become visible after starting a new chat.

## Orientation
| Location | Purpose |
|---|---|
| [Project instructions](.github/copilot-instructions.md) | Active project, roles, binding way of working |
| [Core rules](.github/instructions/Core/) | General writing rules and prose craft |
| [Story canon](.github/instructions/Story/) · [Characters](.github/instructions/Characters/) | UTE premise, world mechanics, series outline, Origins, style DNA, character models |
| [Project workflow](.github/skills/project-start/workflow.md) | Status, version evidence, approval, and check timing |
| [00 - General](<00 - General/>) | Reference material, not a second binding rule set |
| [10 - Outlines](<10 - Outlines/>) | Per series/book: plans, project status, and registers |
| [20 - Chapters](<20 - Chapters/>) | Registered main versions; file naming in its [readme](<20 - Chapters/readme.md>) |
| [30 - Feedbacks](<30 - Feedbacks/>) | Reader and editorial feedback, audits |
| [40 - WorkingStuff](<40 - WorkingStuff/>) | Reports, prompts, revision snapshots, and non-canonical style samples |
| [50 - KDP](<50 - KDP/>) | Compiled and checked publication files, blurbs |
| [60 - Translation](<60 - Translation/>) | Translations with a traceable source version |
| `Covers/` | Cover files |
| [99 - Archive](<99 - Archive/>) | Historical material; excluded by default |

## Continuing work and versions
`<outlines>/<series>/<book>/Project.md` stores the next step, blockers, chapter order, main files, and version-bound checks.

`*_edited.md` and `*_rewritten.md` are candidates. They become the main version only after approval and a secured promotion. Old versions are preserved in revision snapshots, and before every edit of existing text a checkpoint commit is created, so changes stay visible and recoverable. The export reads the chapter register, not simply all Markdown files in a folder.

Changes to the text or to relevant planning invalidate affected earlier checks. A green status is valid only for the file versions actually checked.