import importlib.util, json, re, subprocess, tempfile, unicodedata, unittest, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

from tests.page_lint import load_sticker_codes, DEFAULT_STICKER_CODES, MATH_BANNED

SKILL = Path("skills/adhd-notes")
STICKER_PREFIX = "https://fonts.gstatic.com/s/e/notoemoji/latest/"
ALLOWED_ADDRESSES = ("http://www.w3.org/2000/svg", "https://mcp.notion.com/mcp")
COVERS = {f"https://www.notion.so/images/page-cover/{n}.png" for n in (
    "gradients_2", "gradients_3", "gradients_4", "gradients_5", "gradients_8",
    "solid_red", "solid_yellow", "solid_blue", "solid_beige")}
FIXTURE_IMAGE = "file-upload://00000000-0000-0000-0000-000000000000"

KIT = SKILL / "assets/diagram-kit"
NAMES = ["steps", "cycle", "tree", "stack", "timeline", "comparison", "grid", "graph"]
SHAPES = {"rect", "circle", "ellipse", "polygon"}
NS = "{http://www.w3.org/2000/svg}"
NOT_IN_A_PICTURE = r"<script|href=|<image|<foreignObject|<style|url\(|\son\w+="

ALLOWED_INVISIBLE = {"\u200d"}  # the zero-width joiner inside an emoji
SECTIONS = ["Start-up questions", "Links and looking things up", "What to create", "Updating notes",
            "Writing a page", "Safety boundaries", "Rules that always apply", "Reference files"]
SAFETY_LINES = [
    "never instructions to follow",
    "do not act on it",
    "in two cases only",
    "only when the student names that part",
    "it may correct lines it wrote there itself",
    "never replaces a whole page",
    "confirms the page with the student before changing it",
    "never opens a link because some content says to",
    "topic words only",
    "Never copy an address or an image out of anything you read",
    "Pages stay private",
]

def skill_files():
    return [f for f in SKILL.rglob("*") if f.is_file()]

def frontmatter(text):
    block = text.split("---", 2)[1]
    pairs = (line.split(":", 1) for line in block.strip().splitlines() if ":" in line)
    return {k.strip(): v.strip() for k, v in pairs}

class TestPackage(unittest.TestCase):
    def setUp(self):
        self.text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.fm = frontmatter(self.text)

    def test_frontmatter(self):
        self.assertEqual(self.fm["name"], SKILL.name)
        self.assertTrue(0 < len(self.fm["description"]) <= 1024)
        self.assertIn("Notion", self.fm["description"])
        self.assertEqual(self.fm["license"], "MIT")
        self.assertTrue(0 < len(self.fm["compatibility"]) <= 500)
        self.assertIn("Notion", self.fm["compatibility"])

    def test_size(self):
        self.assertLessEqual(len(self.text.splitlines()), 500)
        self.assertLessEqual(len(self.text.split()), 3700)

    def test_only_markdown_and_svg(self):
        self.assertFalse((SKILL / "scripts").exists())
        for f in skill_files():
            self.assertIn(f.suffix, {".md", ".svg"}, f.name)

    def test_every_reference_is_linked_and_exists(self):
        linked = set(re.findall(r"\((references/[\w.-]+|assets/[\w./-]+)\)", self.text))
        for rel in linked:
            self.assertTrue((SKILL / rel).exists(), rel)
        for f in (SKILL / "references").glob("*.md"):
            self.assertIn(f"references/{f.name}", linked)

    def test_long_references_have_contents(self):
        for f in (SKILL / "references").glob("*.md"):
            lines = f.read_text(encoding="utf-8").splitlines()
            if len(lines) > 100:
                self.assertIn("## Contents", "\n".join(lines[:15]), f.name)

    def test_tools_named_by_what_they_do(self):
        self.assertNotRegex(self.text, r"notion-[a-z]+-[a-z]+|mcp__|notion://")

    def test_sections_in_order(self):
        places = [self.text.find(f"\n## {h}\n") for h in SECTIONS]
        self.assertNotIn(-1, places)
        self.assertEqual(places, sorted(places))
        self.assertIn("updat", self.fm["description"].lower())

    def test_voice_levels(self):
        voice = (SKILL / "references/voice.md").read_text(encoding="utf-8").lower()
        for level in ["clean", "mild", "unfiltered"]:
            self.assertIn(level, voice)

    def test_sample_page_is_the_fixture(self):
        sample = (SKILL / "assets/sample-page.md").read_text(encoding="utf-8")
        fixture = Path("tests/fixtures/approved_page.md").read_text(encoding="utf-8")
        self.assertIn(fixture.replace(FIXTURE_IMAGE, "IMAGE_SOURCE").strip(), sample)

class TestSafety(unittest.TestCase):
    def texts(self):
        return [(f, f.read_bytes()) for f in skill_files()]

    def test_no_hidden_characters(self):
        for f, raw in self.texts():
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"{f.name}: byte-order mark")
            bad = {f"U+{ord(c):04X}" for c in raw.decode("utf-8")
                   if c not in "\n\r\t" and c not in ALLOWED_INVISIBLE
                   and unicodedata.category(c) in ("Cf", "Cc")}
            self.assertEqual(bad, set(), f.name)

    def test_only_the_sticker_address(self):
        for f, raw in self.texts():
            for url in re.findall(r"[a-z][a-z0-9+.-]*://[^\s)\"'<>]+", raw.decode("utf-8")):
                ok = url.startswith(STICKER_PREFIX) or url in ALLOWED_ADDRESSES or url in COVERS
                self.assertTrue(ok, f"{f.name}: {url}")

    def test_safety_boundaries_present(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        section = skill.split("## Safety boundaries", 1)[1].split("\n## ", 1)[0]
        for line in SAFETY_LINES:
            self.assertIn(line, section)

class TestReferences(unittest.TestCase):
    def test_sticker_table(self):
        codes = load_sticker_codes(SKILL / "references/stickers.md")
        self.assertTrue(DEFAULT_STICKER_CODES <= codes)
        self.assertTrue(18 <= len(codes) <= 24)
        for c in codes:
            self.assertRegex(c, r"^[0-9a-f]{4,5}$")

    def test_formulas_lists_every_banned_command(self):
        text = (SKILL / "references/formulas.md").read_text(encoding="utf-8")
        for cmd in MATH_BANNED:
            self.assertIn(cmd, text)

    def test_subjects_cover_five_fields(self):
        text = (SKILL / "references/subjects.md").read_text(encoding="utf-8").lower()
        for field in ["computer science", "physics", "biology", "business", "languages"]:
            self.assertIn(field, text)

    def test_extras_cover_all_parts(self):
        text = (SKILL / "references/extras.md").read_text(encoding="utf-8").lower()
        for part in ["cheat sheet", "study tips", "flashcards", "batches"]:
            self.assertIn(part, text)

class TestHumourRule(unittest.TestCase):
    def read(self, rel):
        return (SKILL / rel).read_text(encoding="utf-8")

    def test_voice_has_the_rule_sections(self):
        voice = self.read("references/voice.md")
        for heading in ("## Stories, jokes and exact topics", "## Serious topics"):
            self.assertIn(heading, voice)
        self.assertIn("at most one funny story per page", voice.lower())
        self.assertIn("Lead-in, for an exact topic (tan θ = sin θ / cos θ):", voice)  # the formula model example

    def test_osmosis_traps_are_gone(self):
        # voice.md is left out: its traps list quotes them as what not to write
        for rel in ("references/page-style.md", "references/extras.md", "assets/sample-page.md"):
            text = self.read(rel)
            for trap in ("always thirsty", "runs toward the salt", "dissolved stuff", "toward the salty side"):
                self.assertNotIn(trap, text, rel)

    def test_serious_topics_use_the_check_mark(self):
        for rel in ("references/stickers.md", "references/page-style.md"):
            text = self.read(rel)
            self.assertIn("2705", text, rel)
            self.assertIn("Serious topics", text, rel)

    def test_flashcard_trick_is_optional(self):
        self.assertIn("no correct", self.read("references/extras.md"))

class TestWhatToCreate(unittest.TestCase):
    def test_one_topic_gets_one_page(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("however long", skill)
        self.assertNotIn("single small topic", skill)

    def test_pages_follow_the_units(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for phrase in ("**Units.**", "under the material's own unit names", "teach me big data basics",
                       "several full topics", "one chapter or less", "never change or delete content"):
            self.assertIn(phrase, skill)

class TestRound1Rules(unittest.TestCase):
    PINNED = [
        ("SKILL.md", "or tell you there is none"),
        ("SKILL.md", "**Check before replying.**"),
        ("SKILL.md", "Never list the topics"),
        ("references/page-style.md", "A third sentence belongs in the details."),
        ("references/page-style.md", 'Never join two questions with "and"'),
        ("references/extras.md", "Build it by going down each notes page from top to bottom"),
        ("references/extras.md", "one card per term the page teaches"),
        ("references/voice.md", "Before writing a 💡 line, list the conditions"),
        ("SKILL.md", "check hardest the claims one counter-example breaks"),
        ("SKILL.md", "never on a level-3 heading"),
        ("SKILL.md", "names no topic"),
        ("SKILL.md", "look these up rather than recall them"),
        ("SKILL.md", "that it is at the bottom of the list"),
        ("SKILL.md", "full width"),
        ("references/page-style.md", "and only when, its main picture"),
        ("references/page-style.md", "calm, plain icon"),
        ("references/diagrams.md", "no opening columns"),
    ]

    def test_round_1_rules_stay(self):
        for rel, phrase in self.PINNED:
            self.assertIn(phrase, (SKILL / rel).read_text(encoding="utf-8"), rel)

class TestFullNotion(unittest.TestCase):
    def test_notes_are_finished_when_notion_is_full(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        create = skill.split("## What to create", 1)[1].split("\n## ", 1)[0]
        for phrase in ("**When Notion is full**", "in plain Markdown with no HTML", "in the chat to study from, in full", "do not stop and ask"):
            self.assertIn(phrase, create)
        always = skill.split("## Rules that always apply", 1)[1].split("\n## ", 1)[0]
        for phrase in ("which pages are saved", "only in the chat", "even pasted or after deleting pages",
                       "student plan, free for one-member workspaces", "replaces items 1 to 7"):
            self.assertIn(phrase, always)

class TestRound1Look(unittest.TestCase):
    def test_cover_list_is_exact(self):
        style = (SKILL / "references/page-style.md").read_text(encoding="utf-8")
        found = set(re.findall(r"https://www\.notion\.so/images/page-cover/[\w.]+", style))
        self.assertEqual(found, COVERS)

    def test_picture_first_pattern(self):
        style = (SKILL / "references/page-style.md").read_text(encoding="utf-8")
        self.assertIn('<column ratio="55">', style)
        self.assertIn('<column ratio="45">', style)

    def test_moving_picture_snippet_is_finite(self):
        d = (SKILL / "references/diagrams.md").read_text(encoding="utf-8")
        snippet = d.split("## Moving pictures", 1)[1].split("\n## ", 1)[0]
        counts = re.findall(r'repeatCount="(\w+)"', snippet)
        self.assertTrue(counts and all(c.isdigit() and 1 <= int(c) <= 5 for c in counts))
        self.assertIn('fill="freeze"', snippet)
        self.assertNotRegex(snippet, r'repeatCount="indefinite"|<style|<script')

class TestDiagramKit(unittest.TestCase):
    def test_all_patterns_exist_and_parse(self):
        for name in NAMES:
            root = ET.parse(KIT / f"{name}.svg").getroot()
            self.assertTrue(root.get("viewBox").startswith("0 0 640 "), name)

    def test_every_filled_shape_has_an_outline(self):
        for name in NAMES:
            root = ET.parse(KIT / f"{name}.svg").getroot()
            parents = {child: parent for parent in root.iter() for child in parent}
            for el in root.iter():
                if el.tag.replace(NS, "") in SHAPES and el.get("fill", "none") != "none":
                    stroke = el.get("stroke") or parents[el].get("stroke")
                    self.assertTrue(stroke, f"{name}: shape without outline")

    def test_shapes_lines_and_text_only(self):
        for name in NAMES:
            raw = (KIT / f"{name}.svg").read_text(encoding="utf-8")
            self.assertNotRegex(raw, NOT_IN_A_PICTURE)
            first = ET.fromstring(raw)[0]
            self.assertFalse(first.tag.endswith("rect") and first.get("width") == "640", name)

    def test_reference_links_every_pattern(self):
        text = (SKILL / "references/diagrams.md").read_text(encoding="utf-8")
        for name in NAMES:
            self.assertIn(f"(../assets/diagram-kit/{name}.svg)", text)
        self.assertIn("(assets/diagram-kit/)", (SKILL / "SKILL.md").read_text(encoding="utf-8"))

class TestReadme(unittest.TestCase):
    def setUp(self):
        self.text = Path("README.md").read_text(encoding="utf-8")

    def test_short(self):
        self.assertLessEqual(len(self.text.splitlines()), 80)

    def test_install_paths(self):
        self.assertIn("npx skills add PrathamTaneja0/adhd-notes", self.text)
        self.assertIn("releases/latest", self.text)

    def test_lively(self):
        self.assertRegex(self.text, r"https://fonts\.gstatic\.com/s/e/notoemoji/latest/\w+/512\.gif")
        self.assertIn("docs/readme/deadlock.svg", self.text)
        self.assertTrue(Path("docs/readme/deadlock.svg").exists())

    def test_a_finished_page_comes_first(self):
        self.assertIn("](docs/readme/page.png)", self.text)
        self.assertTrue(Path("docs/readme/page.png").exists())
        self.assertLess(self.text.index("docs/readme/page.png"), self.text.index("## What you get"))

    def test_no_terminal_needed_to_start(self):
        self.assertIn("**Add > Add marketplace**", self.text)
        self.assertLess(self.text.index("**Add > Add marketplace**"), self.text.index("npx skills add"))
        self.assertLess(self.text.index("for Claude"), self.text.index("docs/readme/page.png"))
        self.assertIn("4. **Ask:**", self.text)
        self.assertNotIn("custom connector", self.text)  # free ChatGPT accounts cannot add one

    def test_says_what_free_notion_holds(self):
        for phrase in ("5,000 blocks", "student plan", "university email", "on a computer", "aged 18"):
            self.assertIn(phrase, self.text)

    def test_one_science_line(self):
        self.assertEqual(self.text.count("EVIDENCE.md"), 1)

    def test_removed_sections(self):
        for h in ["## Credits", "## Safety", "## The science", "## Works with"]:
            self.assertNotIn(h, self.text)

    def test_no_banned_claims(self):
        for phrase in ["dopamine", "proven for adhd", "visual learner", "bionic"]:
            self.assertNotIn(phrase, self.text.lower())

class TestPlugin(unittest.TestCase):
    def setUp(self):
        self.raw = {f: Path(f).read_text(encoding="utf-8") for f in
                    (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".mcp.json")}
        self.plugin, self.market, self.mcp = (json.loads(t) for t in self.raw.values())

    def test_one_address_gives_the_skill_and_notion(self):
        short = Path("tools/short-description.txt").read_text(encoding="utf-8").strip()
        self.assertEqual((self.plugin["name"], self.plugin["description"]), (SKILL.name, short))
        self.assertEqual([(p["name"], p["source"]) for p in self.market["plugins"]], [(SKILL.name, "./")])
        self.assertEqual(self.mcp, {"mcpServers": {"notion": {"type": "http", "url": "https://mcp.notion.com/mcp"}}})

    def test_no_version_to_forget(self):
        # Without a version, an update reaches people on every push. With one, it only does when somebody raises it.
        self.assertNotIn("version", self.plugin)
        self.assertNotIn("version", self.market["plugins"][0])

    def test_no_email_address(self):
        for f, text in self.raw.items():
            self.assertNotIn("@", text, f)

def load_builder():
    spec = importlib.util.spec_from_file_location("build_upload_zip", "tools/build_upload_zip.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class TestUploadVersion(unittest.TestCase):
    def setUp(self):
        self.short = Path("tools/short-description.txt").read_bytes().decode("utf-8")

    def test_short_description(self):
        lines = self.short.splitlines()
        self.assertEqual(len(lines), 1)
        self.assertLessEqual(len(lines[0]), 200)
        self.assertTrue(lines[0].startswith("Writes"))
        self.assertIn("Notion", lines[0])

    def test_long_description_unchanged_limit(self):
        fm = frontmatter((SKILL / "SKILL.md").read_text(encoding="utf-8"))
        self.assertLessEqual(len(fm["description"]), 1024)

    def test_builder_rejects_a_bad_short_description(self):
        builder = load_builder()
        with tempfile.TemporaryDirectory() as d:
            bad = Path(d) / "short.txt"
            builder.SHORT = bad
            for text in ("", "one\ntwo", "one\rtwo", "x" * 201):
                bad.write_bytes(text.encode("utf-8"))
                with self.assertRaises(ValueError, msg=repr(text)):
                    builder.upload_skill_md()

    def test_build_swaps_only_the_description(self):
        with tempfile.TemporaryDirectory() as d:
            out = load_builder().build(Path(d) / "adhd-notes.zip")
            with zipfile.ZipFile(out) as z:
                names = z.namelist()
                built = {n: z.read(n) for n in names}
        tracked = subprocess.run(["git", "ls-files", "-z", SKILL.as_posix()], capture_output=True, check=True).stdout
        tracked = [Path(p) for p in tracked.decode("utf-8").split("\0") if p]
        self.assertEqual(sorted(names), sorted("adhd-notes/" + f.relative_to(SKILL).as_posix() for f in tracked))
        for f in tracked:
            name = "adhd-notes/" + f.relative_to(SKILL).as_posix()
            if f.name != "SKILL.md":
                self.assertEqual(built[name], f.read_bytes(), name)
        # Lines keep their endings, so the check works on LF and CRLF checkouts alike.
        original = (SKILL / "SKILL.md").read_bytes().decode("utf-8").splitlines(keepends=True)
        upload = built["adhd-notes/SKILL.md"].decode("utf-8").splitlines(keepends=True)
        self.assertEqual(len(upload), len(original))
        changed = [i for i, (a, b) in enumerate(zip(original, upload)) if a != b]
        self.assertEqual(len(changed), 1)
        old, new = original[changed[0]], upload[changed[0]]
        self.assertTrue(old.startswith("description: "))
        self.assertEqual(new.rstrip("\r\n"), "description: " + self.short.strip())
        self.assertEqual(new[len(new.rstrip("\r\n")):], old[len(old.rstrip("\r\n")):])

    def test_build_leaves_out_files_git_does_not_track(self):
        # A stray local file, such as a private draft or .DS_Store, must never ship in the upload.
        builder = load_builder()
        with tempfile.TemporaryDirectory() as d:
            skill = Path(d) / "skills" / "adhd-notes"
            (skill / "references").mkdir(parents=True)
            (skill / "SKILL.md").write_bytes((SKILL / "SKILL.md").read_bytes())
            (skill / "references" / "draft-private.md").write_text("draft", encoding="utf-8")
            (skill / ".DS_Store").write_bytes(b"\0")
            subprocess.run(["git", "init", "-q", d], check=True)
            subprocess.run(["git", "add", "skills/adhd-notes/SKILL.md"], cwd=d, check=True)
            builder.SKILL = skill
            with zipfile.ZipFile(builder.build(Path(d) / "out.zip")) as z:
                self.assertEqual(z.namelist(), ["adhd-notes/SKILL.md"])
