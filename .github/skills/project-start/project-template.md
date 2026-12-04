# Project Record Template

Copy the block into `<outlines>/<book>/Project.md` only when actually starting/adopting a project. Replace placeholders with confirmed paths; all paths below are repository-relative. Link to canonical answers instead of copying them.

```markdown
# Project: <book ID>

## Working state
- Working title:
- Phase: setup
- Plan revision: 0
- Style revision: 0
- Last updated:
- Next action:
- Blockers / decisions needed:
- Canonical brief: <link to L0-Bookends.md when created>
- Decisions: <link when created>
- Questions: <link when created>

## Paths
- Outlines: 10 - Outlines/<book>/
- Manuscript: 20 - Chapters/
- Working files: 40 - WorkingStuff/
- Revision snapshots: 40 - WorkingStuff/Revisions/<book>/
- Non-canonical style samples: 40 - WorkingStuff/Style-Samples/<book>/
- Publication: 50 - KDP/
- Translation: 60 - Translation/
- Style profile: .github/instructions/Story/style-dna.instructions.md
- Style status: not-established

## Chapter manifest
| Order | Chapter ID | Main file | Status | QA check ID | Accepted SHA-256 | Release SHA-256 | Open items |
|---|---|---|---|---|---|---|---|

## Revision candidates
| Chapter ID | Candidate file | Based on main SHA-256 | Candidate SHA-256 | Check ID | Decision / snapshot / checkpoint commit |
|---|---|---|---|---|---|

## Checks and gates
| Check ID | Type | Planned scope | Actual scope | Result | Date / reviewer | Open findings |
|---|---|---|---|---|---|---|

### Input evidence for <check ID>
- Plan/style revision:
- Ordered chapter IDs and main paths, when applicable:
- Inputs: <repository-relative file path> = <actual SHA-256>
- Author acceptance/release decision, when applicable:

## Pending rechecks
| Change | Affected chapters / checks / outputs | Required action |
|---|---|---|

## Outputs
| File | Source chapter IDs and hashes / check IDs | Output SHA-256 | Publication-proof result |
|---|---|---|---|

## Translations (add on first use)
| Chapter ID | Language | Source SHA-256 | Target file / SHA-256 | Status |
|---|---|---|---|---|
```

Remove the illustrative input-evidence subsection until there is a real check. Blank hashes mean unverified, not approved. Gate results never come from filenames or the fact that a workflow was invoked.
