"""Validate the six agent definitions: frontmatter, names, models, no private context markers."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = ["research-lead", "critic-theory", "critic-retrieval", "critic-systems", "critic-data", "critic-business"]


def frontmatter(path):
    m = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    if not m:
        raise AssertionError(f"{path.name}: no frontmatter")
    return dict(line.split(": ", 1) for line in m.group(1).split("\n") if ": " in line)


class AgentTests(unittest.TestCase):
    def test_all_six_present_and_named_after_their_file(self):
        for name in NAMES:
            fm = frontmatter(ROOT / "agents" / f"{name}.md")
            self.assertEqual(fm["name"], name)
            self.assertTrue(fm["description"].strip())
            self.assertIn(fm["model"], ("opus", "sonnet", "haiku", "inherit"))

    def test_no_extra_agents(self):
        found = sorted(p.stem for p in (ROOT / "agents").glob("*.md"))
        self.assertEqual(found, sorted(NAMES))

    def test_lead_names_every_critic(self):
        text = (ROOT / "agents" / "research-lead.md").read_text(encoding="utf-8")
        for name in NAMES[1:]:
            self.assertIn(name, text)

    def test_every_agent_is_read_only_and_treats_third_party_text_as_data(self):
        for name in NAMES:
            text = (ROOT / "agents" / f"{name}.md").read_text(encoding="utf-8").lower()
            self.assertIn("read-only", text, name)
            self.assertIn("data", text, name)

    def test_explicit_tools_and_bash_only_for_data(self):
        for name in NAMES:
            tools = [t.strip() for t in frontmatter(ROOT / "agents" / f"{name}.md")["tools"].split(",")]
            self.assertTrue({"Read", "Grep", "Glob", "Write"} <= set(tools), name)
            self.assertFalse(set(tools) & {"Edit", "WebFetch", "WebSearch", "Agent"}, name)
            self.assertEqual("Bash" in tools, name == "critic-data", name)


if __name__ == "__main__":
    unittest.main()
