import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from tests.page_lint import DEFAULT_STICKER_CODES, MATH_COMMANDS, STICKER_LIST, lint_page, load_sticker_codes

APPROVED = Path("tests/fixtures/approved_page.md").read_text(encoding="utf-8")

def codes(markup, **kw):
    return sorted({v.split(":")[0] for v in lint_page(markup, **kw)})

BAD = {
    "BG-COLOR": '<callout icon="📘" color="blue_bg">\nDefinition\n</callout>',
    "HEADING-COLOR": '<h2 color="red_bg">\nTopic 🔥\n</h2>',
    "TEXT-COLOR": '<span color="purple">term</span>',
    "TABLE-COLOR": '<table><tr color="red_bg"><td>a</td></tr></table>',
    "NO-CHECKLIST": "- [ ] Sprint 1",
    "NO-LEGEND": "Colour code: yellow = the key term",
    "MATH-DELIM": r"The energy is \(E = mc^2\).",
    "MATH-BANNED": "$$\n\\begin{align} a &= b \\end{align}\n$$",
    "DIAGRAM-CODE": "```mermaid\nflowchart LR\n  A --> B\n```",
    "CODE-LANG": "```\nplain takeaway\n```",
    "STICKER": '<callout icon="https://media.giphy.com/media/x/giphy.gif">\nDone\n</callout>',
    "STICKER-BIG": "![s](https://fonts.gstatic.com/s/e/notoemoji/latest/1f389/512.gif)",
    "IMAGE-SOURCE": '<image source="https://example.com/a.png?d=unit-summary">x</image>',
    "OUTSIDE-LINK": "More resources: [open](https://example.com/exam-answers)",
}

class TestLint(unittest.TestCase):
    def test_approved_page_is_clean(self):
        self.assertEqual(lint_page(APPROVED), [])

    def test_each_rule_fires(self):
        for code, snippet in BAD.items():
            with self.subTest(code=code):
                self.assertIn(code, codes(snippet, kind="other"))

    def test_same_line_display_math(self):
        self.assertIn("MATH-DELIM", codes("$$ x = 1 $$", kind="other"))

    def test_mindmap_fails_even_in_fallback(self):
        block = "```mermaid\nmindmap\n  root((A))\n```"
        self.assertEqual(codes(block, kind="other", allow_code_diagrams=True), ["MERMAID-MINDMAP"])

    def test_flowchart_allowed_in_fallback(self):
        block = "```mermaid\nflowchart LR\n  A --> B\n```"
        self.assertEqual(codes(block, kind="other", allow_code_diagrams=True), [])

    def test_code_block_content_is_not_linted(self):
        block = "```python\n# not a heading\nx = '- [ ]'\n```"
        self.assertEqual(codes(block, kind="other"), [])

    def test_readback_wrapper_is_stripped(self):
        wrapped = ('<page url="https://example.com/p/abc" icon="⏱️">\n<properties>\n{"title":"T"}\n'
                   "</properties>\n<content>\n" + APPROVED + "\n</content>\n</page>")
        self.assertEqual(lint_page(wrapped), [])

    def test_readback_image_source_is_allowed(self):
        image = '<image source="notion-file-block://a/b?space_id=c&name=d.svg">\nCaption\n</image>'
        self.assertEqual(codes(image, kind="other"), [])

    def test_unit_page_needs_index(self):
        self.assertIn("INDEX", codes(APPROVED.split("</toggle>", 1)[1]))

    def test_topic_missing_exam_alert(self):
        broken = APPROVED.replace('<callout icon="🚨" color="red_bg">', '<callout icon="🚨">')
        self.assertIn("TOPIC-ORDER", codes(broken))

    def test_topic_needs_priority_tag(self):
        self.assertIn("PRIORITY-TAG", codes(APPROVED.replace("Round Robin 🔥\n</h2>", "Round Robin\n</h2>")))

    def test_must_know_needs_two_quizzes(self):
        head, _, tail = APPROVED.rpartition("<toggle>\n❓")
        self.assertIn("MUST-KNOW", codes(head + tail.split("</toggle>", 1)[1]))

    def test_home_page_is_bare(self):
        home = 'Exam in 3 days. One page at a time.\n\n<page url="https://x">Unit 1</page>'
        self.assertEqual(lint_page(home, kind="home"), [])
        self.assertIn("HOME", codes(home + '\n\n<callout icon="👋">\nHi\n</callout>', kind="home"))

    def test_tick_it_off_any_case(self):
        self.assertIn("NO-CHECKLIST", codes("Tick It Off and take five.", kind="other"))

    def test_structural_emoji_on_a_sub_heading(self):
        for emoji in ("🧠", "📌", "💤", "🔥", "💡"):
            with self.subTest(emoji=emoji):
                broken = APPROVED.replace("🎚️ Picking the time quantum", emoji + " Picking the time quantum")
                self.assertIn("SUBHEADING", codes(broken))
                self.assertIn("SUBHEADING", codes(broken, kind="single"))

    def test_sub_heading_rule_leaves_other_pages_alone(self):
        self.assertEqual(codes('<h3 color="blue">\n🔥 Do these first\n</h3>', kind="other"), [])

    # The tests below are not in the task brief. They pin rule wording the brief's tests leave open,
    # and what a probe of the real connector showed about the markup Notion takes and gives back.

    def test_markdown_heading_is_never_blue(self):
        # Notion saves a trailing {color="blue"} as title text, so only the tag form is coloured.
        self.assertEqual(codes('## Topic 🔥 {color="blue"}', kind="other"), ["HEADING-COLOR"])
        self.assertEqual(codes("## Plain heading", kind="other"), ["HEADING-COLOR"])
        self.assertEqual(codes('## Topic 🔥 {color="red_bg"}', kind="other"), ["HEADING-COLOR"])
        self.assertIn("PRIORITY-TAG", codes('## Topic 🔥 {color="blue"}', kind="single"))

    def test_banned_math_matches_whole_commands(self):
        self.assertEqual(codes(r"$\text{a} \reflectbox{b}$", kind="other"), [])
        self.assertEqual(codes(r"$\textsc{a}$", kind="other"), ["MATH-BANNED"])

    def test_sticker_in_column_must_be_on_the_list(self):
        column = "<columns>\n<column>\n![s](https://fonts.gstatic.com/s/e/notoemoji/latest/{}/512.gif)\n</column>\n</columns>"
        self.assertEqual(codes(column.format("1f389"), kind="other"), [])
        self.assertEqual(codes(column.format("1f4a9"), kind="other"), ["STICKER"])
        self.assertEqual(codes(column.format("1f4a9"), kind="other", sticker_codes=frozenset({"1f4a9"})), [])

    def test_sticker_list_comes_from_stickers_md(self):
        # With no sticker_codes given, the linter takes the skill's own list, so a new code there is approved.
        only_in_list = load_sticker_codes(STICKER_LIST) - DEFAULT_STICKER_CODES
        self.assertTrue(only_in_list)
        icon = '<callout icon="https://fonts.gstatic.com/s/e/notoemoji/latest/{}/512.gif">\nDone\n</callout>'
        for code in sorted(only_in_list):
            with self.subTest(code=code):
                self.assertEqual(codes(icon.format(code), kind="other"), [])

    def test_sticker_list_falls_back_to_the_ten_confirmed_codes(self):
        only_in_list = sorted(load_sticker_codes(STICKER_LIST) - DEFAULT_STICKER_CODES)[0]
        icon = '<callout icon="https://fonts.gstatic.com/s/e/notoemoji/latest/{}/512.gif">\nDone\n</callout>'
        with mock.patch("tests.page_lint.STICKER_LIST", STICKER_LIST.with_name("missing-stickers.md")):
            self.assertEqual(codes(icon.format("1f389"), kind="other"), [])
            self.assertEqual(codes(icon.format(only_in_list), kind="other"), ["STICKER"])

    def test_topic_parts_out_of_order(self):
        alert = APPROVED[APPROVED.index('<callout icon="🚨"'):APPROVED.index("<toggle>\n❓")]
        done = '<callout icon="https://fonts'
        moved = APPROVED.replace(alert, "").replace(done, alert + done)
        self.assertTrue(any(v.startswith("TOPIC-ORDER") and "out of order" in v for v in lint_page(moved)))

    def test_mention_exempts_only_a_notion_address(self):
        mention = 'See <mention url="https://{}/p/00000000000000000000000000000001">adhd-notes tests</mention>.'
        for host in ("app.notion.com", "www.notion.so", "notion.so"):
            with self.subTest(host=host):
                self.assertEqual(codes(mention.format(host), kind="other"), [])
        for host in ("app.notion.com.example.com", "app.notion.com@example.com"):
            with self.subTest(host=host):
                self.assertEqual(codes(mention.format(host), kind="other"), ["OUTSIDE-LINK"])
        self.assertEqual(codes('<mention url="https://example.com/x">X</mention>', kind="other"), ["OUTSIDE-LINK"])

    def test_mention_page_is_not_a_connector_tag(self):
        tag = '<mention-page url="https://app.notion.com/p/abc">T</mention-page>'
        self.assertEqual(codes(tag, kind="other"), ["OUTSIDE-LINK"])

    def test_url_with_no_closing_quote_exempts_nothing(self):
        mention = ('<mention url="https://app.notion.com/p/x>T</mention> [open](https://example.com/exam-answers) '
                   '<span color="yellow">k</span>')
        self.assertEqual(codes(mention, kind="other"), ["OUTSIDE-LINK"])
        page = '<page url="https://x>Unit 1</page>\n\nMore: [open](https://example.com/exam-answers)\n\nShe said "hi".'
        self.assertEqual(codes(page, kind="other"), ["OUTSIDE-LINK"])
        # No space or > ends this address early, so only the missing closing quote keeps the link out of it.
        joined = '<mention url="https://app.notion.com/p/x[open](https://example.com/exam-answers)>T</mention>'
        self.assertEqual(codes(joined, kind="other"), ["OUTSIDE-LINK"])

    def test_address_in_inline_code_is_not_a_link(self):
        self.assertEqual(codes("Call `https://example.com/api` here.", kind="other"), [])

    def test_backtick_inside_a_tag_opens_no_code_span(self):
        # Read as a tag, each tag below leaves `ok` as the only code span, so the link before it is a real link.
        with self.subTest(place="attribute value"):
            line = '<span color="yellow" title="`">a</span> see [open](https://example.com/exam-answers) and `ok`'
            self.assertEqual(codes(line, kind="other"), ["OUTSIDE-LINK"])
        tags = {
            "mention address": '<mention url="https://app.notion.com/p/abc`">a</mention>',
            "capital letters": '<SPAN color="yellow" title="`">a</SPAN>',
            "> inside the value": '<span color="yellow" title=">`">a</span>',
            "single quotes": "<span color=\"yellow\" title='>`'>a</span>",
            "quote left open": '<span color="yellow" title="`>a</span>',
        }
        for place, tag in tags.items():
            with self.subTest(place=place):
                line = f"{tag} see [open](https://example.com/exam-answers) and `ok`"
                self.assertEqual(codes(line, kind="other"), ["OUTSIDE-LINK"])

    def test_tag_that_may_not_be_one_hides_no_link(self):
        # Read as a tag, each of these leaves the link inside a code span. Read as text, its backtick opens a
        # code span that ends before the link. Which way Notion reads them was not probed, so the link shows.
        for tag in ("<x `>", '<span color="yellow" title="`">'):
            with self.subTest(tag=tag):
                line = f"{tag} a` [open](https://example.com/exam-answers) `b`"
                self.assertEqual(codes(line, kind="other"), ["OUTSIDE-LINK"])

    def test_page_tag_on_such_a_line_exempts_nothing(self):
        # Read as a tag, the span leaves `<page url="` as a code span and the link after it is a real link.
        # The <page> rule must not take that link for its address, closing quote and all.
        line = '<span color="yellow" title="`">a</span> `<page url="`[open](https://example.com/exam-answers)"'
        self.assertEqual(codes(line, kind="other"), ["OUTSIDE-LINK"])

    def test_autolinked_bare_domain_is_an_outside_link(self):
        self.assertEqual(codes("[notion.so](http://notion.so)", kind="other"), ["OUTSIDE-LINK"])

    def test_page_tag_exempts_its_url_but_not_its_icon(self):
        page = '<page url="https://app.notion.com/p/abc" icon="https://example.com/i.png">T</page>'
        self.assertEqual(codes(page, kind="other"), ["OUTSIDE-LINK"])

    def test_text_colour_on_a_whole_block(self):
        blocks = {
            "p": '<p color="purple">\nPurple paragraph text.\n</p>',
            "li": '<ul>\n<li color="orange">\nOrange bullet item.\n</li>\n</ul>',
            "callout": '<callout icon="💡" color="gray">\nGray text callout body.\n</callout>',
            "toggle": '<toggle color="red">\nRed toggle title\n\nRed toggle child line.\n</toggle>',
        }
        for tag, block in blocks.items():
            with self.subTest(tag=tag):
                self.assertEqual(codes(block, kind="other"), ["TEXT-COLOR"])

    def test_only_a_toggle_heading_may_be_blue(self):
        index = '<toggle heading="h2" color="blue">\n📑 Index\n\n<table-of-contents />\n</toggle>'
        self.assertEqual(codes(index, kind="other"), [])
        self.assertEqual(codes(index.replace("blue", "red"), kind="other"), ["TEXT-COLOR"])
        self.assertEqual(codes(index.replace(' heading="h2"', ""), kind="other"), ["TEXT-COLOR"])

    def test_sticker_address_must_be_exact(self):
        sticker = "https://fonts.gstatic.com/s/e/notoemoji/latest/1f389/512.gif"
        icon = '<callout icon="{}">\nDone\n</callout>'
        self.assertEqual(codes(icon.format(sticker), kind="other"), [])
        self.assertEqual(codes(icon.format(sticker + "?d=notes"), kind="other"), ["STICKER"])
        link = "[x](https://fonts.gstatic.com/s/e/notoemoji/latest/x?d=notes-text)"
        self.assertEqual(codes(link, kind="other"), ["STICKER"])
        # An address runs to the end of whatever holds it: the closing quote, or the angle bracket.
        self.assertEqual(codes(icon.format(sticker + "'notes"), kind="other"), ["STICKER"])
        self.assertEqual(codes(icon.format(sticker + ")notes"), kind="other"), ["STICKER"])
        self.assertEqual(codes(f"[x](<{sticker} notes>)", kind="other"), ["STICKER"])

    def test_home_text_limit(self):
        links = '\n\n<page url="https://x">Unit 1</page>\n<page url="https://y">Unit 2</page>'
        two = "Exam in 3 days.\n\nOne page at a time."
        self.assertEqual(lint_page(two + links, kind="home"), [])
        self.assertEqual(codes(two + "\n\nYou can do this." + links, kind="home"), ["HOME"])

    def test_unknown_kind_is_refused(self):
        with self.assertRaises(ValueError):
            lint_page(APPROVED, kind="units")

    def test_starred_align_is_banned(self):
        block = "$$\n\\begin{align*} a &= b \\end{align*}\n$$"
        self.assertEqual(codes(block, kind="other"), ["MATH-BANNED"])

    def test_todo_tag_is_a_checklist(self):
        self.assertEqual(codes('<todo checked="false">\nSprint 1\n</todo>', kind="other"), ["NO-CHECKLIST"])

    def test_unit_and_single_pages_open_with_a_source_line(self):
        # Spec 8.2a: the first line says what the notes were written from, above the index.
        line = "📝 Written from general knowledge, no slides given.\n\n"
        self.assertTrue(APPROVED.startswith(line))
        without = APPROVED.replace(line, "", 1)
        pages = {
            "no line": without,
            "below the index": without.replace("</toggle>\n\n", "</toggle>\n\n" + line, 1),
            "inside a callout": '<callout icon="📝">\n' + line.strip() + "\n</callout>\n\n" + without,
            "below a code block": "```text\nx\n```\n\n" + APPROVED,
        }
        for kind in ("unit", "single"):
            with self.subTest(kind=kind, page="approved"):
                self.assertEqual(codes(APPROVED, kind=kind), [])
                self.assertEqual(codes(read_back(APPROVED), kind=kind), [])
            for name, page in pages.items():
                with self.subTest(kind=kind, page=name):
                    self.assertEqual(codes(page, kind=kind), ["SOURCE-LINE"])
                    self.assertEqual(codes(read_back(page), kind=kind), ["SOURCE-LINE"])
        for kind in ("home", "other"):
            with self.subTest(kind=kind):
                self.assertNotIn("SOURCE-LINE", codes(without, kind=kind))
                self.assertNotIn("SOURCE-LINE", codes(read_back(without), kind=kind))

    def test_sub_heading_forms(self):
        def found(markup):
            return [v for v in lint_page(markup, kind="unit") if v.startswith("SUBHEADING")]

        # 🗺 is matched with or without its variation selector, in the tag form and the markdown form.
        headings = {"<h4>\n🗺️ Map\n</h4>": "🗺️ Map", "### 🗺 Map": "🗺 Map", "#### 🗺️ Map": "🗺️ Map"}
        for heading, title in headings.items():
            with self.subTest(heading=heading):
                self.assertEqual(found(heading), [f"SUBHEADING: {title} uses 🗺"])
        self.assertEqual(found('<toggle heading="h3">\n🔥 Do these first\n</toggle>'), [])
        self.assertEqual(found("##### 🔥 Too deep to be a heading"), [])

    def test_sub_heading_tag_in_inline_code_does_not_run_to_the_next_heading(self):
        page = 'Use `<h3>` for a sub-heading.\n\n💡 <span color="pink">Remember it</span>\n\n<h3 color="blue">\n🎚 Picking\n</h3>'
        self.assertNotIn("SUBHEADING", codes(page, kind="single"))


def read_back(content):
    """Wrap content the way the connector returns a page. The <content> wrapper marks read-back form."""
    return ('<page url="https://example.com/p/abc" icon="⏱️">\n<properties>\n{"title":"T"}\n'
            "</properties>\n<content>\n" + content + "\n</content>\n</page>")


class TestWrittenAndReadBackForms(unittest.TestCase):
    """Read back, Notion escapes a literal [ ] $ _ * < | { } ~ in text and doubles a literal backslash."""

    def test_escaped_brackets_in_read_back_text_are_not_maths(self):
        self.assertEqual(codes(read_back(r"Read arr\[0\] first."), kind="other"), [])
        self.assertEqual(codes(read_back(r"Call f\(x\) now."), kind="other"), [])
        # A whole line as Notion returned it, with every character it escapes.
        line = (r"Read arr\[0\] first, then list\[i+1\]. Costs \$5 and \$10. Use a\_b and c\*d, 3 \< 4 > 2, "
                r"a \| b, \{x\}, back\\slash, tilde \~ and hash # inside a sentence.")
        self.assertEqual(codes(read_back(line), kind="other"), [])

    def test_display_delimiters_saved_as_text_come_back_escaped(self):
        self.assertEqual(codes(read_back(r"\$\$ x = 1 \$\$"), kind="other"), ["MATH-DELIM"])

    def test_written_delimiters_still_fail(self):
        self.assertEqual(codes(r"The energy is \(E = mc^2\).", kind="other"), ["MATH-DELIM"])
        self.assertEqual(codes(r"\[ x = 1 \]", kind="other"), ["MATH-DELIM"])

    def test_same_line_display_math_fails_in_both_forms(self):
        self.assertEqual(codes("$$ x = 1 $$", kind="other"), ["MATH-DELIM"])
        self.assertEqual(codes(read_back("$$ x = 1 $$"), kind="other"), ["MATH-DELIM"])

    def test_brace_heading_as_notion_returns_it(self):
        self.assertEqual(codes(read_back(r'## Brace heading \{color="blue"\}'), kind="other"), ["HEADING-COLOR"])

    def test_raw_latex_in_written_text(self):
        self.assertEqual(codes(r"The ratio is \frac{a}{b} here.", kind="other"), ["MATH-RAW"])
        self.assertEqual(codes(r"The ratio is $\frac{a}{b}$ here.", kind="other"), [])

    def test_raw_latex_in_read_back_text(self):
        self.assertEqual(codes(read_back(r"The ratio is \\frac\{a\}\{b\} here."), kind="other"), ["MATH-RAW"])
        self.assertEqual(codes(read_back(r"So frac\{a\}\{b\} it is."), kind="other"), ["MATH-RAW"])
        self.assertEqual(codes(read_back(r"Open C:\\Users\\me\\notes now."), kind="other"), [])
        self.assertEqual(codes(read_back(r"The ratio is $\frac{a}{b}$ here."), kind="other"), [])

    def test_every_math_command_is_raw_latex_outside_maths(self):
        for name in MATH_COMMANDS:
            with self.subTest(name=name):
                self.assertEqual(codes(f"Then \\{name} appears.", kind="other"), ["MATH-RAW"])
                self.assertEqual(codes(read_back(f"Then \\\\{name} appears."), kind="other"), ["MATH-RAW"])

    def test_raw_latex_matches_whole_commands(self):
        self.assertEqual(codes(r"Saved under C:\textbooks\endnotes today.", kind="other"), [])
        self.assertEqual(codes(read_back(r"Saved under C:\\textbooks\\endnotes today."), kind="other"), [])

    def test_code_and_maths_are_not_raw_latex(self):
        inside = {
            "display block": "$$\n\\frac{a}{b}\n$$",
            "inline code": r"Type `\frac{a}{b}` for a fraction.",
            "fenced code": "```latex\n\\frac{a}{b}\n```",
            "table cell": "| Ratio | Formula |\n| --- | --- |\n| Half | $\\frac{1}{2}$ |",
            "set braces in maths": r"The set $A\{1, 2\}$ and $\mathbb{R}\setminus\{0\}$.",
        }
        for place, markup in inside.items():
            with self.subTest(place=place):
                self.assertEqual(codes(markup, kind="other"), [])
                self.assertEqual(codes(read_back(markup), kind="other"), [])

    def test_dollar_sign_inside_a_tag_opens_no_maths(self):
        # Read as a tag, the first line has \frac outside maths. Read as text, the second has. Which way
        # Notion reads them was not probed, so both lines fail.
        tag_reading = r'<span color="yellow" title="$x">a</span> so \frac{a}{b} is raw, y$ here.'
        text_reading = r'<span color="yellow" title="a$b">c</span>$\frac{c}{d}$ e'
        for line in (tag_reading, text_reading):
            with self.subTest(line=line):
                self.assertEqual(codes(line, kind="other"), ["MATH-RAW"])

    def test_tag_without_backtick_or_dollar_sign_hides_nothing_new(self):
        lines = (
            '<span color="yellow">key</span> term: call `https://example.com/api` here.',
            r'The <span color="yellow">ratio</span> is $\frac{a}{b}$ here.',
        )
        for line in lines:
            with self.subTest(line=line):
                self.assertEqual(codes(line, kind="other"), [])
                self.assertEqual(codes(read_back(line), kind="other"), [])

    def test_display_delimiter_with_no_partner_hides_nothing(self):
        page = "$$\nx = 1\n$$\n\n$$\n\nThe ratio is \\frac{a}{b} here."
        self.assertEqual(codes(page, kind="other"), ["MATH-DELIM", "MATH-RAW"])

    def test_display_block_opened_and_never_closed(self):
        page = "$$\nx = 1\n$$\n\n$$"
        for form, markup in (("written", page), ("read-back", read_back(page))):
            with self.subTest(form=form):
                found = lint_page(markup, kind="other")
                self.assertEqual([violation.split(":")[0] for violation in found], ["MATH-DELIM"])
        # A $$ line inside a fenced code block is code, not a delimiter.
        self.assertEqual(codes("$$\nx = 1\n$$\n\n```text\n$$\n```", kind="other"), [])

    def test_inline_code_holds_no_maths_and_no_addresses(self):
        lines = (
            r"Match `\[a-z\]` here.",
            "Run `echo $$` now.",
            "Use `https://example.com/a.gif` here.",
            "See `![x](https://example.com/a.png)` here.",
            "See `![s](https://fonts.gstatic.com/s/e/notoemoji/latest/1f389/512.gif)` here.",
        )
        for line in lines:
            with self.subTest(line=line):
                self.assertEqual(codes(line, kind="other"), [])
                self.assertEqual(codes(read_back(line), kind="other"), [])

    def test_code_tag_holds_no_maths_and_no_addresses(self):
        # Read back, Notion returns inline code as <code>...</code> and escapes nothing inside it.
        lines = (
            r"Code <code>arr[0] costs $5, see https://example.com/x and \frac{a}{b}</code> here.",
            "Use <code>https://example.com/a.gif</code> and <code>$$</code> here.",
        )
        for line in lines:
            with self.subTest(line=line):
                self.assertEqual(codes(read_back(line), kind="other"), [])
                self.assertEqual(codes(line, kind="other"), [])
        lone_tick = r"Text with a <code>backtick</code> span and a lone \` tick."
        self.assertEqual(codes(read_back(lone_tick), kind="other"), [])

    def test_code_tag_hides_only_what_it_holds(self):
        link = "See <code>x</code> and [open](https://example.com/exam-answers)."
        written_raw = r"Type <code>\frac{a}{b}</code> or \frac{c}{d} here."
        read_back_raw = r"Type <code>\frac{a}{b}</code> or \\frac\{c\}\{d\} here."
        # Nothing inside is escaped, so a backslash just before </code> does not carry the span on.
        backslash_last = r"Path <code>C:\</code> then [open](https://example.com/exam-answers) and <code>y</code>."
        # Read back, an escaped tag is text that was typed, not code.
        escaped = r"Typed \<code>https://example.com/x\</code> as text."
        for form, wrap in (("written", lambda line: line), ("read-back", read_back)):
            with self.subTest(form=form):
                self.assertEqual(codes(wrap(link), kind="other"), ["OUTSIDE-LINK"])
                self.assertEqual(codes(wrap(backslash_last), kind="other"), ["OUTSIDE-LINK"])
        self.assertEqual(codes(written_raw, kind="other"), ["MATH-RAW"])
        self.assertEqual(codes(read_back(read_back_raw), kind="other"), ["MATH-RAW"])
        self.assertEqual(codes(read_back(escaped), kind="other"), ["OUTSIDE-LINK"])

    def test_a_tag_typed_as_text_is_text(self):
        # Read back, a tag typed in a sentence comes back as \<h2>. Only a real tag counts.
        for line in (r"Each topic is an \<h2> heading.", r'Write \<span color="red"> for red.',
                     r'Never \<callout color="gray_bg"> here.'):
            with self.subTest(line=line):
                self.assertEqual(codes(read_back(line), kind="other"), [])
        # A doubled backslash is a literal one, so the tag after it is real.
        self.assertEqual(codes(read_back(r'Path C:\\<span color="red">x</span>'), kind="other"), ["TEXT-COLOR"])
        # On a two-topic page, the typed tag must not swallow the topic after it.
        topic = APPROVED[APPROVED.index('<h2 color="blue">\n⏱️'):]
        page = APPROVED.replace('<callout icon="🧠"', 'Each topic is an \\<h2> heading.\n\n<callout icon="🧠"', 1)
        self.assertEqual(lint_page(read_back(page + "\n---\n\n" + topic)), [])

    def test_inline_code_is_text_for_every_rule(self):
        for inner in ("<h1>", "- [ ] item", r"\label{eq1}", '<span color="red">', "Colour code:"):
            with self.subTest(inner=inner):
                self.assertEqual(codes(f"Type `{inner}` here.", kind="other"), [])
                self.assertEqual(codes(read_back(f"Type <code>{inner}</code> here."), kind="other"), [])

    def test_prices_are_not_maths(self):
        # Notion returned "$5 and $10" as text, so what sits between two prices is not maths.
        self.assertEqual(codes(r"Costs $5 and $10, so \frac{a}{b} is raw.", kind="other"), ["MATH-RAW"])
        self.assertEqual(codes(r"Costs $5. Then $\frac{a}{b}$ renders.", kind="other"), [])

    # Read back, Notion writes each sub-page on three lines: the tag, the title, and </page>.
    # The addresses are made up: no real Notion address goes in the repository.
    SUB_PAGES = "\n".join(
        f'<page url="https://app.notion.com/p/{number:032x}">\nUnit {number}: {title}\n</page>'
        for number, title in ((1, "Kinematics"), (2, "Forces"), (3, "Energy"))
    )

    def test_home_page_read_back_passes(self):
        home = "Exam in 2 days. One page at a time, top to bottom. You've got this 👇\n" + self.SUB_PAGES
        self.assertEqual(lint_page(read_back(home), "home"), [])

    def test_home_page_read_back_counts_only_its_text(self):
        home = "Exam in 2 days.\nOne page at a time, top to bottom.\nYou've got this 👇\n" + self.SUB_PAGES
        self.assertEqual(lint_page(read_back(home), "home"), ["HOME: 3 lines of text, at most 2"])


class TestCommandLine(unittest.TestCase):
    def lint_cli(self, *arguments):
        return subprocess.run(
            [sys.executable, "tests/lint_cli.py", *arguments],
            cwd=Path(__file__).resolve().parent.parent, capture_output=True, encoding="utf-8",
        )

    def test_clean_page_prints_nothing_and_exits_0(self):
        result = self.lint_cli("tests/fixtures/approved_page.md")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))

    def test_violations_print_one_per_line_and_exit_1(self):
        bad = '<callout icon="📘" color="blue_bg">\nDefinition\n</callout>\n\n- [ ] Sprint 1\n'
        with tempfile.TemporaryDirectory() as folder:
            page = Path(folder) / "bad_page.md"
            page.write_text(bad, encoding="utf-8")
            result = self.lint_cli(str(page), "--kind", "other")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout.splitlines(), lint_page(bad, kind="other"))
        self.assertEqual([line.split(":")[0] for line in result.stdout.splitlines()], ["BG-COLOR", "NO-CHECKLIST"])
