"""Lint Notion page markup against the look the owner approved (design spec 8.2a and 8.4 to 8.11).

A builder tool: it lives outside the skill folder and checks pages in tests and test runs.

Markup comes in two forms. Written form is what gets sent to the connector. Read-back form is a page
fetched through it, inside a <content> wrapper: there Notion has put a backslash in front of a literal
[ ] $ _ * < | { } ~ in ordinary text and doubled a literal backslash. It escapes nothing in code or maths.
"""
import itertools
import re
from pathlib import Path

STICKER_PREFIX = "https://fonts.gstatic.com/s/e/notoemoji/latest/"
IMAGE_PREFIXES = ("file-upload://", "notion-file-block://", STICKER_PREFIX)
# The ten codes confirmed on 2026-12-10. The linter uses them only when the skill's sticker list is missing.
DEFAULT_STICKER_CODES = frozenset(
    {"1f389", "1f9e0", "1f525", "1f680", "1f3c6", "1f4a1", "1f4aa", "2705", "1f92f", "1f973"}
)
# Found from this file, not the working directory, so the linter reads the same list from anywhere.
STICKER_LIST = Path(__file__).resolve().parent.parent / "skills" / "adhd-notes" / "references" / "stickers.md"
MATH_BANNED = (
    r"\label", r"\ref", r"\eqref", r"\DeclareMathOperator", r"\mbox", r"\textsc", "eqnarray",
    r"\hfill", r"\cline", r"\multicolumn", r"\require", r"\href", r"\includegraphics",
)
MATH_COMMANDS = (
    "frac", "sqrt", "sum", "int", "prod", "lim", "text", "mathrm", "mathbf", "begin", "end", "left",
    "right", "cdot", "times", "pm", "leq", "geq", "neq", "approx", "infty", "alpha", "beta", "gamma",
    "delta", "theta", "lambda", "mu", "pi", "sigma", "omega", "vec", "hat", "bar", "ce", "boxed",
    "partial", "nabla", "rightarrow",
)
KINDS = ("unit", "single", "home", "other")

_BG_ALLOWED = {("🧠", "blue_bg"), ("🚨", "red_bg")}
_TEXT_COLORS = ("yellow", "green", "pink")
_NOT_TOPICS = ("🗺", "🃏", "📌")
_PRIORITY_TAGS = ("🔥", "⭐", "💤")
# Structural emojis and priority tags each have their own place on a page, never a level-3 or level-4 heading.
_SUB_HEADING_EMOJIS = ("📝", "📑", "🗺", "🧠", "🚨", "💡", "❓", "🃏", "📌") + _PRIORITY_TAGS
_HOME_BLOCKS = (
    ("heading", r"<h[1-4]\b|^[ \t]*#{1,4}[ \t]"),
    ("callout", r"<callout\b"),
    ("toggle", r"<toggle\b"),
    ("image", r"<image\b|!\["),
    ("table", r"<table\b|^[ \t]*\|"),
)

_TAG = re.compile(r"<([a-z][\w-]*)\b([^<>]*)>")
_CALLOUT = re.compile(r"<callout\b([^>]*)>")
_QUIZ = re.compile(r"<toggle\b[^>]*>\s*❓")
# An address runs to the end of whatever holds it, so that nothing can ride along behind a sticker.
_ADDRESS = re.compile(
    r'="(https?://[^"]*)"'  # a whole attribute value
    r"|<(https?://[^<>\n]*)>"  # a target in angle brackets, which may hold spaces
    r"|\]\((https?://[^)\s]*)"  # a markdown link or image target
    r"|(https?://[^\s<]+)",  # anywhere else, up to the next space
    re.I,
)
# Only a url whose quote closes straight after the address is exempt, so an open quote cannot take in a link.
_LINK_TAG = re.compile(r'(<(page|mention)\s(?:[^>]*?\s)?url=")([^"<>\s]*)(?=")')
_NOTION_ADDRESS = re.compile(r"https?://(?:app\.notion\.com|www\.notion\.so|notion\.so)(?:[/?#].*)?", re.I)
# An escaped character, an inline code span, what may be a tag, or maths on one line: $$...$$ or $...$.
# Whichever starts first wins, as in CommonMark, so a backtick or a dollar sign inside a tag opens no span.
# How Notion reads one there was not probed, so _hide_spans hides nothing on a line that has such a tag.
# Read back, inline code is <code>...</code>, with nothing inside escaped; it is tried before the tag.
# A tag runs from < and a letter or / to its >. A quoted value may hold a > of its own, unless no quote
# closes it. Notion returned "$5 and $10" as text, so $...$ follows pandoc: no space just inside either $,
# no digit after the last.
_SPAN = re.compile(
    r"\\."
    r"|(?P<code><code>.*?</code>|(?<!`)(?P<ticks>`+)(?!`).+?(?<!`)(?P=ticks)(?!`))"
    r"""|(?P<tag><[A-Za-z/](?:(?:"[^"\n]*"|'[^'\n]*'|[^<>\n"'])*|[^<>\n]*)>)"""
    r"|(?P<maths>\$\$.+?\$\$|\$(?![\s$])(?:\\.|[^$\\\n])*?(?<!\s)\$(?!\d))"
)
_IMAGE = re.compile(r'<image\b[^>]*\bsource="([^"]*)"|!\[[^\]]*\]\(([^)\s]*)')
_FENCE = re.compile(r"\s*(`{3,}|~{3,})([^`]*)$")
_MD_HEADING = re.compile(r"^[ \t]*#{1,4}[ \t].*$", re.M)
_LEVEL2 = re.compile(r'<h2\b[^>]*>(.*?)</h2>|^##[ \t]+([^\n]*)$|<toggle\b[^>]*\bheading="h2"', re.S | re.M)
_LEVEL3_OR_4 = re.compile(r"<h([34])\b[^>]*>((?:(?!\n[ \t]*\n).)*?)</h\1>|^[ \t]*#{3,4}[ \t]+([^\n]*)$", re.S | re.M)
_BANNED = re.compile(
    r"\\begin\{align\*?\}|(?:" + "|".join(map(re.escape, MATH_BANNED)) + r")(?![A-Za-z])"
)
_COMMAND = "(?:" + "|".join(MATH_COMMANDS) + ")(?![A-Za-z])"
_RAW_WRITTEN = re.compile(r"\\" + _COMMAND)
# Read back, a command typed outside maths has its backslash doubled and its braces escaped, as in
# \\frac\{a\}\{b\}. The second pattern is a command that lost its backslash on the way: frac\{a\}\{b\}.
_RAW_READ_BACK = re.compile(r"\\\\" + _COMMAND + r"|[A-Za-z]+\\\{")


def _cells(line):
    return [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]


def load_sticker_codes(path: Path) -> frozenset[str]:
    """Return the Code column of the sticker table in stickers.md."""
    lines = path.read_text(encoding="utf-8").splitlines()
    header = next((at for at, line in enumerate(lines) if line.startswith("|") and "Code" in _cells(line)), None)
    if header is None:
        raise ValueError(f"{path} has no table with a Code column")
    column = _cells(lines[header]).index("Code")
    rows = itertools.takewhile(lambda line: line.startswith("|"), lines[header + 2:])  # past the --- row
    return frozenset(_cells(row)[column] for row in rows)


def _listed_sticker_codes():
    return load_sticker_codes(STICKER_LIST) if STICKER_LIST.exists() else DEFAULT_STICKER_CODES


def _attr(attrs, name):
    found = re.search(rf'\b{name}="([^"]*)"', attrs)
    return found.group(1) if found else ""


def _bare(text):
    # Notion may or may not keep the emoji variation selector, so comparisons ignore it.
    return text.replace("\ufe0f", "").strip()


def _split_code(text):
    """Return the text outside fenced code blocks, and each block as (language, body)."""
    prose, blocks, fence = [], [], None
    for line in text.split("\n"):
        mark = _FENCE.match(line)
        if fence is None and mark:
            fence = mark.group(1)
            blocks.append((mark.group(2).strip().partition(" ")[0].lower(), []))
        elif fence is None:
            prose.append(line)
        elif mark and mark.group(1).startswith(fence) and not mark.group(2).strip():
            fence = None
        else:
            blocks[-1][1].append(line)
    return "\n".join(prose), [(language, "\n".join(body)) for language, body in blocks]


def _topics(text):
    """Return (heading text, body) per topic: a level-2 heading and what follows it.

    A heading that is not blue counts as a topic too. HEADING-COLOR fails that page either way.
    """
    heads = list(_LEVEL2.finditer(text))
    topics = []
    for head, following in zip(heads, heads[1:] + [None]):
        title = next((group for group in head.groups() if group is not None), None)
        if title is None:  # a toggle heading ends the topic before it but is not a topic
            continue
        title = title.strip()
        if not title.startswith(_NOT_TOPICS):
            topics.append((title, text[head.end():following.start() if following else len(text)]))
    return topics


def _topic_parts(body):
    """The parts TOPIC-ORDER wants, in order, each with the places it starts in a topic body."""
    callouts = [
        (found.start(), _bare(_attr(found.group(1), "icon")), _attr(found.group(1), "color"))
        for found in _CALLOUT.finditer(body)
    ]
    return (
        ("🧠 blue_bg callout", [at for at, icon, color in callouts if (icon, color) == ("🧠", "blue_bg")]),
        ('<span color="yellow">', [found.start() for found in re.finditer(r'<span\b[^>]*\bcolor="yellow"', body)]),
        ("🚨 red_bg callout", [at for at, icon, color in callouts if (icon, color) == ("🚨", "red_bg")]),
        ("❓ toggle", [found.start() for found in _QUIZ.finditer(body)]),
        ("sticker callout", [at for at, icon, _ in callouts if icon.startswith(STICKER_PREFIX)]),
    )


def _image_sources(text):
    return [tag_source or markdown_source for tag_source, markdown_source in _IMAGE.findall(text)]


def _addresses(text):
    return ["".join(places) for places in _ADDRESS.findall(text)]


def _unsure(line):
    """True when a tag on the line holds a backtick or a dollar sign.

    What is a span on such a line depends on how the tag is read, and Notion's reading was not probed.
    """
    return any(found["tag"] and re.search(r"[`$]", found["tag"]) for found in _SPAN.finditer(line))


def _hide_spans(text, maths=False):
    """Return the text without its inline code spans and, with maths=True, without its maths either.

    An _unsure line comes back whole, so that nothing on it is hidden by a span that may not be one.
    """
    if maths:
        lines = text.split("\n")
        bare = [at for at, line in enumerate(lines) if line.strip() == "$$"]
        # The $$ lines pair up from the top. A last one with no partner opens no block and hides nothing.
        for start, end in reversed(list(zip(bare[::2], bare[1::2]))):
            del lines[start:end + 1]
        text = "\n".join(lines)

    def hide(line):
        if _unsure(line):
            return line
        return _SPAN.sub(lambda found: " " if found["code"] or (maths and found["maths"]) else found[0], line)

    return "\n".join(map(hide, text.split("\n")))


def _bg_color(text):
    out = []
    for tag, attrs in _TAG.findall(text):
        color, icon = _attr(attrs, "color"), _attr(attrs, "icon")
        if color.endswith("_bg") and not (tag == "callout" and (_bare(icon), color) in _BG_ALLOWED):
            out.append(f"BG-COLOR: {f'{tag} {icon}'.strip()} uses {color}")
    return out


def _heading_color(text):
    out = [
        f"HEADING-COLOR: {found.group(0)} is not blue"
        for found in re.finditer(r"<h[1-4]\b([^>]*)>", text)
        if _attr(found.group(1), "color") != "blue"
    ]
    # Notion saves a trailing {color="blue"} as title text, so a markdown heading is never coloured.
    out += [
        f"HEADING-COLOR: {line.strip()} is not blue, only the tag form takes a colour"
        for line in _MD_HEADING.findall(text)
    ]
    return out


def _text_color(text):
    out = [
        f"TEXT-COLOR: span uses {color}"
        for color in re.findall(r'<span\b[^>]*\bcolor="([^"]*)"', text)
        if color not in _TEXT_COLORS
    ]
    # The look has no text colour on a whole block. Headings come under HEADING-COLOR, and a toggle
    # heading may be blue like them.
    out += [
        f"TEXT-COLOR: {tag} uses {color}"
        for tag, attrs in _TAG.findall(text)
        if tag not in ("span", "h1", "h2", "h3", "h4")
        and (color := _attr(attrs, "color"))
        and not color.endswith("_bg")
        and not (tag == "toggle" and _attr(attrs, "heading") and color == "blue")
    ]
    return out


def _table_color(text):
    return [f"TABLE-COLOR: <{tag}> has a color" for tag in re.findall(r"<(tr|td|th|col)\b[^>]*\bcolor=", text)]


def _index(text):
    for attrs, inner in re.findall(r"<toggle\b([^>]*)>(.*?)</toggle>", text, re.S):
        title, _, body = inner.strip().partition("\n")
        if _attr(attrs, "heading") == "h2" and "📑" in title and "<table-of-contents" in body:
            return []
    return ["INDEX: no 📑 h2 toggle heading holding a table of contents"]


def _no_checklist(text):
    return [f"NO-CHECKLIST: {hit}" for hit in re.findall(r"- \[[ x]\]|<todo|tick it off", text, re.I)]


def _no_legend(text):
    return [f"NO-LEGEND: {hit}" for hit in re.findall(r"Colou?r code:", text)]


def _math_delim(text, readback):
    text = _hide_spans(text)  # an inline code span is text, so `echo $$` and `\[a-z\]` are fine there
    if readback:
        # Read back, \[ is an ordinary bracket that Notion escaped, so \[ and \( say nothing here.
        # Display delimiters that were saved as plain text come back as \$\$.
        out = [f"MATH-DELIM: {hit}" for hit in re.findall(r"\\\$\\\$", text)]
    else:
        # The lookbehind lets a LaTeX line break with spacing, \\[2pt], through.
        out = [f"MATH-DELIM: {hit}" for hit in re.findall(r"(?<!\\)\\[(\[]", text)]
    out += [
        f"MATH-DELIM: $$ shares a line: {line.strip()}"
        for line in text.split("\n")
        if "$$" in line and line.strip() != "$$"
    ]
    if sum(line.strip() == "$$" for line in text.split("\n")) % 2:
        out.append("MATH-DELIM: a $$ display block is opened and never closed")
    return out


def _math_raw(text, readback):
    raw = _RAW_READ_BACK if readback else _RAW_WRITTEN
    return [f"MATH-RAW: {hit} is outside maths" for hit in raw.findall(_hide_spans(text, maths=True))]


def _math_banned(text):
    return [f"MATH-BANNED: {hit}" for hit in _BANNED.findall(text)]


def _diagram_code(blocks):
    return ["DIAGRAM-CODE: mermaid code block" for language, _ in blocks if language == "mermaid"]


def _mermaid_mindmap(blocks):
    return [
        "MERMAID-MINDMAP: mermaid mindmap block"
        for language, body in blocks
        if language == "mermaid" and body.split()[:1] == ["mindmap"]
    ]


def _code_lang(blocks):
    # Notion reads a block written with no language back as javascript, so this only sees written form.
    return ["CODE-LANG: code block with no language" for language, _ in blocks if not language]


def _sticker(text, sticker_codes):
    approved = {f"{STICKER_PREFIX}{code}/512.gif" for code in sticker_codes}
    return [
        f"STICKER: {address} is not an approved sticker"
        for address in _addresses(_hide_spans(text))
        if (".gif" in address.lower() or address.startswith(STICKER_PREFIX)) and address not in approved
    ]


def _sticker_big(text):
    outside_columns = re.sub(r"<column\b[^>]*>.*?</column>", "", _hide_spans(text), flags=re.S)
    return [
        f"STICKER-BIG: {source} is an image outside a column"
        for source in _image_sources(outside_columns)
        if source.startswith(STICKER_PREFIX)
    ]


def _image_source(text):
    return [
        f"IMAGE-SOURCE: {source}"
        for source in _image_sources(_hide_spans(text))
        if not source.startswith(IMAGE_PREFIXES)
    ]


def _outside_link(text):
    shown = _hide_spans(text)  # line for line: no line is added or taken away
    unsure = [_unsure(line) for line in text.split("\n")]

    def without_exempt_address(found):
        opening, tag, address = found.groups()
        lines = slice(shown.count("\n", 0, found.start()), shown.count("\n", 0, found.end()) + 1)
        exempt = tag == "page" or _NOTION_ADDRESS.fullmatch(address)
        return opening if exempt and not any(unsure[lines]) else found[0]

    # An address in an inline code span is text. A <page> may point anywhere, a <mention> only at Notion.
    # Neither holds on an _unsure line: no span is hidden there, and no tag that touches it is exempt,
    # because what looks like a tag there may lie in a code span and take a real link for its address.
    text = _LINK_TAG.sub(without_exempt_address, shown)
    return [
        f"OUTSIDE-LINK: {address}" for address in _addresses(text) if not address.startswith(STICKER_PREFIX)
    ]


def _source_line(markup):
    # Spec 8.2a: the page opens with a plain line that says what the notes were written from.
    first = next((line.strip() for line in markup.split("\n") if line.strip()), "")
    if first.startswith("📝"):
        return []
    return [f"SOURCE-LINE: the first line does not start with 📝: {first or 'the page is empty'}"]


def _topic_order(topics):
    out = []
    for title, body in topics:
        reached = -1
        for part, places in _topic_parts(body):
            later = [at for at in places if at > reached]
            if later:
                reached = later[0]
            else:
                out.append(f"TOPIC-ORDER: {title}: {part} {'out of order' if places else 'missing'}")
    return out


def _priority_tag(topics):
    return [
        f"PRIORITY-TAG: {title} does not end with 🔥, ⭐ or 💤"
        for title, _ in topics
        if not _bare(title).endswith(_PRIORITY_TAGS)
    ]


def _sub_heading(text):
    titles = [(tag_title or markdown_title).strip() for _, tag_title, markdown_title in _LEVEL3_OR_4.findall(text)]
    return [
        f"SUBHEADING: {title} uses {emoji}"
        for title in titles
        for emoji in _SUB_HEADING_EMOJIS
        if emoji in _bare(title)
    ]


def _must_know(topics):
    return [
        f"MUST-KNOW: {title} has {quizzes} ❓ toggles, needs 2"
        for title, body in topics
        if _bare(title).endswith("🔥") and (quizzes := len(_QUIZ.findall(body))) < 2
    ]


def _home(text):
    out = [f"HOME: home page has a {block}" for block, pattern in _HOME_BLOCKS if re.search(pattern, text, re.M)]
    # Read back, Notion writes a sub-page on three lines: the tag, the title, and </page>. None of them is text.
    text = re.sub(r"<page\b[^>]*>.*?</page>", "", text, flags=re.S)
    lines = [line for line in text.split("\n") if line.strip() and not line.lstrip().startswith("<page")]
    if len(lines) > 2:
        out.append(f"HOME: {len(lines)} lines of text, at most 2")
    return out


def lint_page(
    markup: str,
    kind: str = "unit",
    allow_code_diagrams: bool = False,
    sticker_codes: frozenset[str] | None = None,
) -> list[str]:
    """Return the violations in a page's markup, each as "CODE: detail". Empty means the page passes.

    With no sticker_codes, a sticker must be on the skill's own list in stickers.md.
    """
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {KINDS}, got {kind!r}")
    readback = "<content>" in markup  # a page read back through the connector
    if readback:
        markup = markup.split("<content>", 1)[1].rsplit("</content>", 1)[0]
    text, blocks = _split_code(markup)
    # Inline code is text, and so is an escaped \< (a tag typed as text). Escapes pair up from the left,
    # so in \\<span> the backslash is literal and the tag is real.
    text = re.sub(r"\\.", lambda found: "  " if found[0] == "\\<" else found[0], _hide_spans(text))

    out = []
    for rule in (
        _bg_color, _heading_color, _text_color, _table_color, _no_checklist, _no_legend,
        _math_banned, _sticker_big, _image_source, _outside_link,
    ):
        out += rule(text)
    out += _math_delim(text, readback) + _math_raw(text, readback)
    out += _sticker(text, _listed_sticker_codes() if sticker_codes is None else sticker_codes)
    if not allow_code_diagrams:
        out += _diagram_code(blocks)
    out += _mermaid_mindmap(blocks) + _code_lang(blocks)
    if kind == "unit":
        out += _index(text)
    if kind in ("unit", "single"):
        topics = _topics(text)
        out += _source_line(markup) + _topic_order(topics) + _priority_tag(topics) + _must_know(topics)
        out += _sub_heading(text)
    if kind == "home":
        out += _home(text)
    return out
