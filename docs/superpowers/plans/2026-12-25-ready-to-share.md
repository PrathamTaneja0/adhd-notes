# Ready to share Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the skill easy for a student to start with, and make it finish the notes when Notion is full.

**Architecture:** One short rule in SKILL.md, three small JSON files at the root that make the repository its own Claude plugin, a README that leads with a finished page and the no-terminal steps, and one GitHub job that runs the tests that already exist.

**Tech Stack:** Markdown, JSON, Python 3 and its built-in test runner (tests only), GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-25-ready-to-share-design.md`

## Global Constraints

- SKILL.md: at most 3,700 words and 500 lines. README.md: at most 80 lines.
- The skill folder holds only `.md` and `.svg` files. SKILL.md names no connector tool by its exact name.
- No personal details in any tracked file: no email address, no Notion page address.
- No change to the frontmatter description or to `tools/short-description.txt`.
- Stage named paths only. LF line endings.

## Review Focus

1. Notion fills up in the middle of a page: the student is told that page is only partly there, and gets the missing part in the chat. (Task 2)
2. Old pages in the workspace look like space to free: nothing is deleted or offered for deletion. (Task 2)
3. The connector refuses for another reason, such as no access to a parent page: the rule does not fire, and the skill does not call Notion full. (Task 2)
4. Someone already has the Notion connector: adding the plugin gives one set of Notion tools, not two. The plugin uses the same address as Notion's own connector. (Task 3)
5. `npx skills add` finds the skill twice, once through the plugin files. It must find one. (Task 3)

---

### Task 1: The three failing tests

**Files:** Modify `tests/test_skill_package.py`, `skills/adhd-notes/SKILL.md`

- [ ] **Step 1: Allow Notion's own connector address.** Add `"https://mcp.notion.com/mcp"` to `ALLOWED_ADDRESSES`. Pull request 2 put it in SKILL.md on purpose.
- [ ] **Step 2: Remove the repeated list.** Delete "What to read, by situation:" and its seven bullets from "Writing a page". Step 3 there points to "Reference files" instead. Anything the deleted bullets say that "Reference files" does not moves into it.
- [ ] **Step 3: Run** `python -m pytest -q tests/test_skill_package.py`. Expected: only `TestReadme::test_short` fails (Task 5 fixes it).
- [ ] **Step 4: Commit.**

### Task 2: The rule for a full Notion

**Files:** Modify `skills/adhd-notes/SKILL.md`, `tests/test_skill_package.py`, `evals/requests.md`

- [ ] **Step 1: Watch it fail.** Fresh agents with today's skill and a stand-in connector: one small topic with Notion already full (5 runs), and two units with Notion filling up after the first (3 runs). Write down what they do.
- [ ] **Step 2: Write the failing test.** A class `TestFullNotion` checks that SKILL.md holds the rule's key phrases: that nothing is deleted to make room, that the rest is written in the chat, and that the reply says which pages are saved.
- [ ] **Step 3: Write the rule** as one short paragraph in "What to create", after "Big requests", aimed at what step 1 showed. Add its line to the closing reply list.
- [ ] **Step 4: Run the same requests with the rule**, plus one run where the refusal is about access and not space. Read every reply. Tighten the wording until all pass.
- [ ] **Step 5: Add E20 and E21** to `evals/requests.md`, and run all tests.
- [ ] **Step 6: Commit.**

### Task 3: One address to paste

**Files:** Create `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.mcp.json`. Test: `tests/test_skill_package.py`

- [ ] **Step 1: Write the failing test.** A class `TestPlugin`:

```python
def test_plugin_points_at_the_skill(self):
    plugin, market = load(".claude-plugin/plugin.json"), load(".claude-plugin/marketplace.json")
    self.assertEqual(plugin["name"], SKILL.name)
    self.assertEqual(plugin["description"], Path("tools/short-description.txt").read_text(encoding="utf-8").strip())
    self.assertEqual([(p["name"], p["source"]) for p in market["plugins"]], [(SKILL.name, "./")])
    self.assertEqual(load(".mcp.json"), {"mcpServers": {"notion": {"type": "http", "url": "https://mcp.notion.com/mcp"}}})

def test_plugin_files_hold_no_email(self):
    for f in PLUGIN_FILES:
        self.assertNotIn("@", Path(f).read_text(encoding="utf-8"), f)
```

- [ ] **Step 2: Write the three files.** Plugin and marketplace name `adhd-notes`, display name `ADHD Notes`, author and owner `PrathamTaneja0`, license `MIT`, no `version`.
- [ ] **Step 3: Check for real.** `claude plugin validate .` passes. In an empty settings folder, add this repository as a marketplace, install the plugin, and see one skill and one Notion server. `npx skills add <this folder> --list` shows one skill.
- [ ] **Step 4: Commit.**

### Task 4: A finished page to look at

**Files:** Create `docs/readme/page.png`

- [ ] **Step 1: Redraw the page** with a throwaway script outside the repository, from the real text of a page the skill wrote about deadlock: title, first topic's summary box, story, picture and definition, then its exam alert, quiz and done line. Notion's own sizes, colours and light background. No workspace name, address or person in it.
- [ ] **Step 2: Look at it** at README width. The text is readable, and nothing is cut in the middle of a line. Under 500 KB.
- [ ] **Step 3: Commit** together with Task 5.

### Task 5: The README

**Files:** Modify `README.md`, `tests/test_skill_package.py`

- [ ] **Step 1: Write the failing tests** in `TestReadme`: the page picture is there and exists; the claude.ai steps come before the terminal command; `PrathamTaneja0/adhd-notes` is given as the address to paste; the words "custom connector" are gone; the free-space line names 5,000 blocks and the student plan.
- [ ] **Step 2: Rewrite** from the top to "Use it": header, page picture, what you get, start on claude.ai, other agents, connecting Notion, Notion's free space. Every statement about a button or a limit matches the official page it came from.
- [ ] **Step 3: Run all tests.** Expected: all pass.
- [ ] **Step 4: Commit.**

### Task 6: Run the tests on every change

**Files:** Create `.github/workflows/tests.yml`

- [ ] **Step 1: One job** on push to `main` and on pull requests: check out, Python 3.13, `python -m unittest discover -t . -s tests`. Nothing to install. Read-only permissions.
- [ ] **Step 2: Commit.** It runs for the first time on the pull request.

### Task 7: Fresh eyes

- [ ] **Step 1:** Independent readers check the README's facts against the official pages, follow it as a new student, read the rule for loopholes, and read the whole diff.
- [ ] **Step 2:** Fix what holds up. Run all tests again.
- [ ] **Step 3:** Show the owner. Nothing is pushed before a yes.
