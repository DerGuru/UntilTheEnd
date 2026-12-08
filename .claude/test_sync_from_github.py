import importlib.util
import pathlib
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = pathlib.Path(__file__).with_name("sync-from-github.py")
SPEC = importlib.util.spec_from_file_location("claude_sync", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)


class WrapperTests(unittest.TestCase):
    def test_committed_wrappers_match_sources_and_regenerate_identically(self):
        with tempfile.TemporaryDirectory() as directory:
            output = pathlib.Path(directory)
            with patch.multiple(
                sync, SKILLS_OUT=output / "skills", AGENTS_OUT=output / "agents"
            ):
                sync.sync_skills()
                sync.sync_agents()
                first = {
                    path.relative_to(output): path.read_bytes()
                    for path in output.rglob("*.md")
                }
                sync.sync_skills()
                sync.sync_agents()
                second = {
                    path.relative_to(output): path.read_bytes()
                    for path in output.rglob("*.md")
                }
            self.assertEqual(first, second)
            saved = {
                path.relative_to(sync.ROOT / ".claude"): path.read_bytes()
                for folder in (sync.SKILLS_OUT, sync.AGENTS_OUT)
                for path in folder.rglob("*.md")
            }
            self.assertEqual(first, saved, "Regenerate wrappers; remove obsolete ones.")
            for source in sync.SKILLS_SRC.glob("*/SKILL.md"):
                original = sync.parse_frontmatter(source)
                wrapper = sync.parse_frontmatter(output / "skills" / source.parent.name / "SKILL.md")
                self.assertEqual(original, wrapper)

    def test_role_permissions_preloads_and_reader_boundary(self):
        reader = sync.parse_frontmatter(sync.AGENTS_OUT / "beta-reader.md")
        self.assertEqual(reader["tools"], "Read, Grep, Glob")
        self.assertEqual(reader["omitClaudeMd"], "true")
        self.assertNotIn("skills", reader)
        for source in sync.AGENTS_SRC.glob("*.agent.md"):
            slug = source.name.removesuffix(".agent.md")
            original = sync.parse_frontmatter(source)
            target = sync.AGENTS_OUT / f"{slug}.md"
            wrapper = sync.parse_frontmatter(target)
            self.assertEqual(wrapper["description"], original["description"])
            self.assertIn(f".github/agents/{source.name}", target.read_text(encoding="utf-8"))
            expected_tools = [
                mapped
                for tool in sync.parse_list(original["tools"], source, "tools")
                for mapped in sync.TOOL_MAP[tool]
            ]
            self.assertEqual(wrapper["tools"].split(", "), list(dict.fromkeys(expected_tools)))
            self.assertEqual(
                sync.parse_list(wrapper.get("skills", "[]"), target, "skills"),
                sync.parse_list(original.get("skills", "[]"), source, "skills"),
            )
            if slug != "beta-reader":
                self.assertNotIn("omitClaudeMd", wrapper)

    def test_bom_crlf_quotes_manual_flag_and_arguments_survive_generation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            source = root / "sources" / "sample" / "SKILL.md"
            source.parent.mkdir(parents=True)
            source.write_bytes(
                (
                    "---\r\n"
                    "name: sample\r\n"
                    "description: 'Author''s guide: preserve meaning'\r\n"
                    'argument-hint: "[book] \\"title\\""\r\n'
                    "disable-model-invocation: true\r\n"
                    "---\r\n"
                    "Canonical body only.\r\n"
                ).encode("utf-8-sig")
            )
            before = source.read_bytes()
            with patch.multiple(sync, SKILLS_SRC=root / "sources", SKILLS_OUT=root / "out"):
                sync.sync_skills()
            target = root / "out" / "sample" / "SKILL.md"
            wrapper = sync.parse_frontmatter(target)
            self.assertEqual(wrapper["description"], "Author's guide: preserve meaning")
            self.assertEqual(wrapper["argument-hint"], '[book] "title"')
            self.assertEqual(wrapper["disable-model-invocation"], "true")
            text = target.read_text(encoding="utf-8")
            self.assertIn("Arguments: $ARGUMENTS", text)
            self.assertIn(".github/skills/sample/SKILL.md", text)
            self.assertNotIn("Canonical body only.", text)
            self.assertEqual(before, source.read_bytes())

    def test_invalid_metadata_fails_without_emitting_a_wrapper(self):
        cases = [
            ("tools: ['read', 'unknown']", "Unmapped tool"),
            ("tools: []", "No mapped tools"),
            ("tools: [read]", "Expected a quoted inline list"),
            ("tools: ['read']\nskills: ['missing']", "Unknown skill"),
            ("tools: ['read']\nextra: |\n  multiline", "Unsupported frontmatter"),
            ("tools: ['read']\ntools: ['edit']", "Duplicate frontmatter"),
        ]
        for fields, message in cases:
            with self.subTest(fields=fields), tempfile.TemporaryDirectory() as directory:
                root = pathlib.Path(directory)
                source = root / "sources" / "sample.agent.md"
                source.parent.mkdir()
                source.write_text(
                    f"---\nname: Sample\ndescription: 'Test role'\n{fields}\n---\n",
                    encoding="utf-8",
                )
                with patch.multiple(
                    sync,
                    AGENTS_SRC=source.parent,
                    AGENTS_OUT=root / "out",
                    SKILLS_SRC=root / "skills",
                ):
                    with self.assertRaisesRegex(SystemExit, message):
                        sync.sync_agents()
                self.assertFalse((root / "out").exists())


if __name__ == "__main__":
    unittest.main()
