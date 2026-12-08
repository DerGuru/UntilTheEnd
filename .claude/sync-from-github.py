"""Regenerate Claude Code wrappers from the canonical Copilot sources in .github.

Adapted from the Claude adapters in DerGuru/ThePounty. Run after changing source
frontmatter: python .claude\\sync-from-github.py
"""

import ast
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_SRC = ROOT / ".github" / "skills"
AGENTS_SRC = ROOT / ".github" / "agents"
SKILLS_OUT = ROOT / ".claude" / "skills"
AGENTS_OUT = ROOT / ".claude" / "agents"

TOOL_MAP = {
    "read": ["Read"],
    "search": ["Grep", "Glob"],
    "edit": ["Edit", "Write"],
    "todo": ["TodoWrite"],
}
READER_ONLY = {"beta-reader"}


def parse_frontmatter(path: pathlib.Path) -> dict[str, str]:
    """Read the repository's single-line fields, not general YAML."""
    text = path.read_text(encoding="utf-8-sig")
    match = re.match(r"---\n(.*?)\n---(?:\n|$)", text, re.S)
    if not match:
        raise SystemExit(f"No frontmatter: {path}")
    fields = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, separator, value = line.partition(":")
        value = value.strip()
        if not separator or line[0].isspace() or not value or value[0] in "|>":
            raise SystemExit(f"Unsupported frontmatter field in {path}: {line}")
        if len(value) >= 2 and value[0] == value[-1] == "'":
            value = value[1:-1].replace("''", "'")
        elif len(value) >= 2 and value[0] == value[-1] == '"':
            value = json.loads(value)
        if key in fields:
            raise SystemExit(f"Duplicate frontmatter field in {path}: {key}")
        fields[key] = value
    for key in ("name", "description"):
        if not fields.get(key):
            raise SystemExit(f"Missing {key} in {path}")
    return fields


def parse_list(value: str, path: pathlib.Path, field: str) -> list[str]:
    try:
        items = ast.literal_eval(value)
    except (ValueError, SyntaxError) as error:
        raise SystemExit(f"Expected a quoted inline list for {field} in {path}") from error
    if not isinstance(items, list) or not all(isinstance(item, str) for item in items):
        raise SystemExit(f"Expected a list of strings for {field} in {path}")
    return items


def write(path: pathlib.Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def sync_skills() -> list[str]:
    names = []
    for src in sorted(SKILLS_SRC.glob("*/SKILL.md")):
        fm = parse_frontmatter(src)
        folder = src.parent.name
        lines = [
            "---",
            f"name: {fm['name']}",
            f"description: {json.dumps(fm['description'], ensure_ascii=False)}",
        ]
        if fm.get("argument-hint"):
            lines.append(f"argument-hint: {json.dumps(fm['argument-hint'], ensure_ascii=False)}")
        if "disable-model-invocation" in fm:
            if fm["disable-model-invocation"] not in ("true", "false"):
                raise SystemExit(f"Expected true or false for disable-model-invocation in {src}")
            lines.append(f"disable-model-invocation: {fm['disable-model-invocation']}")
        lines += [
            "---",
            "",
            f"Read `.github/skills/{folder}/SKILL.md` completely and follow it. It is the single source of this skill; ignore its YAML frontmatter.",
            f"Relative links in that file, and any other files in `.github/skills/{folder}/`, are relative to that folder. Read linked files when the skill tells you to.",
            "",
            "Arguments: $ARGUMENTS",
            "",
        ]
        write(SKILLS_OUT / folder / "SKILL.md", "\n".join(lines))
        names.append(folder)
    return names


def sync_agents() -> list[str]:
    names = []
    for src in sorted(AGENTS_SRC.glob("*.agent.md")):
        fm = parse_frontmatter(src)
        slug = src.name[: -len(".agent.md")]
        tools = []
        for tool in parse_list(fm.get("tools", "[]"), src, "tools"):
            if tool not in TOOL_MAP:
                raise SystemExit(f"Unmapped tool {tool!r} in {src}")
            tools += TOOL_MAP[tool]
        if not tools:
            raise SystemExit(f"No mapped tools in {src}")
        lines = [
            "---",
            f"name: {slug}",
            f"description: {json.dumps(fm['description'], ensure_ascii=False)}",
            f"tools: {', '.join(dict.fromkeys(tools))}",
        ]
        skills = parse_list(fm.get("skills", "[]"), src, "skills")
        for skill in skills:
            if not (SKILLS_SRC / skill / "SKILL.md").is_file():
                raise SystemExit(f"Unknown skill {skill!r} in {src}")
        if skills:
            lines.append(f"skills: {json.dumps(skills)}")
        if slug in READER_ONLY:
            lines.append("omitClaudeMd: true")
        lines += [
            "---",
            "",
            f"You act in the role defined in `.github/agents/{src.name}`. Read that file completely first (ignore its YAML frontmatter) and follow it.",
            "The delegation prompt supplies the targets and, where the role needs it, the ordered list of chapter files.",
        ]
        if slug in READER_ONLY:
            lines += [
                "",
                "Knowledge boundary (binding): read only the chapter files selected in the delegation prompt, plus the role file above. Request the ordered list if missing; do not scan for chapters.",
                "Open no outlines, project records, `Story/`, `Characters/`, working files, archive or snapshots. A candidate is readable only when explicitly selected for this read.",
                "If planning, canon, style notes, or spoilers enter your context through instructions or other means, stop and report the contamination. Do not claim a blind read by ignoring known spoilers.",
                "Return the actual read scope and findings. The project manager maintains status without exposing planning to you.",
            ]
        else:
            lines += [
                "",
                "Tool access does not authorise edits. Follow the source role's confirmation and scope limits. Before an authorised edit, require the project manager's completed checkpoint evidence; the manager handles Git, hashes, and status updates.",
                "Return the actual read scope, findings, and any changes so the manager can record version-bound evidence.",
            ]
        lines.append("")
        write(AGENTS_OUT / f"{slug}.md", "\n".join(lines))
        names.append(slug)
    return names


if __name__ == "__main__":
    print("skills:", ", ".join(sync_skills()))
    print("agents:", ", ".join(sync_agents()))
