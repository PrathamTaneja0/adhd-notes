# Page style

The look of every notes page, the running order of a topic, and the Notion markup that produces both. The approved page is `assets/sample-page.md`: when unsure, do what it does. It predates picture first (see "The look"), so all its pictures sit under their text.

## Contents

- The look
- Page settings
- How a page opens
- Running order of a topic
- Priorities
- Emojis and stickers
- Markup patterns
- Pages and links
- Reading a page back

## The look

- **Two coloured boxes, no more.** The 🧠 TL;DR box (blue background) opens a topic. The 🚨 exam alert box (red background) closes it. No other block has a background colour.
- **Plain blocks.** Quiz toggles and the "done" box have no colour.
- **Three text colours, each with one meaning**, on words only:
  - yellow and bold: a key term
  - green: the result, or what something leads to
  - pink: a punchline or a memory trick
- No other text colour anywhere, and never a colour set on a paragraph, list item, callout or toggle as a block. Text colour goes only on a span, which may hold a whole sentence.
- **Headings** are blue text, never a background. Level 2 for topics, level 3 for sub-sections. Every heading starts with an emoji. A topic heading ends with its priority tag.
- **Index:** a level-2 toggle heading "📑 Index" at the top of the page, holding Notion's table of contents, so every entry is clickable.
- **No colour-code legend.** The student learns the colours by using them.
- **No checklists**, no to-do boxes, and no wording about ticking things off.
- **A divider** between topics.
- **Tables** are plain: no colour on any cell, row or column.
- **Pictures** sit on their own line under the text they explain, with a caption, apart from picture first.
- **Picture first.** When a topic's core idea is a shape (a cycle, a graph, a structure, a process or a comparison), and only when, its main picture sits beside the opening: the TL;DR box, the story and the definition on the left, the picture on the right. The student sees the idea before reading the details. Only a picture about as tall as it is wide (the viewBox no wider than 1.4 times its height) goes beside the text. A wide, flat picture, such as a left-to-right chain, would sit small with empty space under it, so it goes under the opening text at full width instead, and the topic has no columns. The topic's other pictures stay under their text. A topic whose idea is not a shape, such as a word list or a grammar rule, has no columns.
- **Variety.** The running order never changes; the look does. Pages in a set differ in cover and icon, and topics differ in their kind of picture, in picture first, and now and then in a moving picture (diagrams.md). Variety comes from what fits each topic: never add a block, a colour or a movement just to look different.
- **Code** goes in a code block with its language named.
- **Any language.** The structural emojis, tags and attributes are the same in every language. The words beside them (labels such as "TL;DR", "Exam-ready definition", "Remember it" and "Exam alert", headings, captions) follow the language of the notes.

## Page settings

Set these in the call that creates the page. They are settings, not markup: if the connector has no setting for one, leave it out, and never put it on the page instead.

- **Full width**, for every page.
- **Icon:** a plain emoji that fits the page, such as 🔒 for deadlock, 🧬 for a genetics unit or 📋 for the cheat sheet, and never a structural emoji (see "Emojis and stickers"). A serious topic (voice.md, "Serious topics") gets a calm, plain icon, never a joke. The home page keeps its sticker icon.
- **Cover:** one of these Notion gallery covers, and no other picture or address. Pages in one set get different covers while the list lasts.
  - https://www.notion.so/images/page-cover/gradients_2.png
  - https://www.notion.so/images/page-cover/gradients_3.png
  - https://www.notion.so/images/page-cover/gradients_4.png
  - https://www.notion.so/images/page-cover/gradients_5.png
  - https://www.notion.so/images/page-cover/gradients_8.png
  - https://www.notion.so/images/page-cover/solid_red.png
  - https://www.notion.so/images/page-cover/solid_yellow.png
  - https://www.notion.so/images/page-cover/solid_blue.png
  - https://www.notion.so/images/page-cover/solid_beige.png

## How a page opens

A unit page opens like this, and its topics follow:

```text
📝 Written from your slides.

<toggle heading="h2">
📑 Index

<table-of-contents />
</toggle>

<h2 color="blue">
🗺️ The whole unit on one screen
</h2>

<image source="IMAGE_SOURCE">Unit 3 at a glance</image>

---
```

1. **The 📝 line** comes first: plain text starting with 📝, with no colour, no bold and no box. It says what the page was written from: the student's material, general knowledge, or general knowledge checked on the web.
2. **The index.**
3. **The mind map:** one picture of the whole unit, under the heading "🗺️ The whole unit on one screen".
4. **A divider**, then the first topic.

A single-topic page opens with the 📝 line and the index, has no mind map, and ends with a recap: see "📌 Recap" in extras.md.

## Running order of a topic

Every topic, whatever its priority, gets these twelve parts in this order. A part is left out only when the topic has nothing for it: a picture (5) needs a process, structure, comparison, timeline, cycle or graph that the text and tables do not already show, and a formula card (7) needs a formula.

1. **Heading:** level 2, blue, an emoji first, the priority tag last.
2. **TL;DR box** (🧠, blue background): the whole topic in at most two sentences. A third sentence belongs in the details.
3. **A story or analogy** from student life, ending in a pink punchline. It is plain by default; a funny one is rare, at most one per page. A must-know topic, or one whose idea is abstract, adds a second example as its own paragraph, opening with what the two share, with no pink. An exact topic (a formula, derivation, calculation, grammar rule, code syntax, date, named list or word-for-word definition) has a short lead-in instead, with no story, joke or pink, and a serious topic has no joke or pink punchline. See "Stories, jokes and exact topics" and "Serious topics" in voice.md.
4. **The exam-ready definition:** formal and precise, each key term bold and yellow.
5. **A picture**, where the topic has a process, structure, comparison, timeline, cycle or graph. Never one that only decorates. Picture first may set it beside parts 2 to 4 (see "The look").
6. **The details**, as short lists or tables, under level-3 headings when there are sub-sections. Results in green.
7. **A formula card**, where the topic has a formula: the equation, what each symbol means with its unit, one worked example with numbers, the result in green.
8. **"💡 Remember it":** a mnemonic or memory line in pink. It rebuilds the content exactly or states the rule short with its condition, and is never only a joke.
9. **Exam alert box** (🚨, red background): what to write or do in the exam to get the marks, and where marks are lost.
10. **Quiz toggles** (❓): at least one, and at least two for a must-know topic. The question is visible; the short answer is inside. Each question asks for one fact, term, step or comparison. Never join two questions with "and": a question that needs two answers becomes two toggles.
11. **The "done" box:** plain, with a sticker as its icon.
12. **Divider.**

## Priorities

- Every topic heading ends with one tag: 🔥 must-know, ⭐ likely, 💤 if time. The tag is in the heading, so it shows in the index too.
- Decide the tag from the best evidence you have, in this order: past papers, then the syllabus weighting, then what the student's material stresses, then what is commonly examined in the subject.
- The exam date never changes a tag.
- A 🔥 topic gets extras on top of the full running order: a second example (part 3; in an exact topic, a case and a contrasting case at the end of the lead-in) and at least two quiz toggles (part 10).
- 💤 tells the student what to study last. It is never a reason to write less: no topic in scope is dropped or thinned.

## Emojis and stickers

Emojis are a core feature. One starts every heading, they are the box icons, and they can sit in story lines and punchlines.

Structural emojis keep one meaning everywhere. Never use one of them for anything else, not even in a story line, a sub-heading or a list:

| Emoji | Meaning |
| --- | --- |
| 📝 | what the page was written from |
| 📑 | index |
| 🗺️ | mind map |
| 🧠 | TL;DR box |
| 🚨 | exam alert box |
| 💡 | remember it |
| ❓ | quiz toggle |
| 🃏 | flashcards |
| 📌 | recap |
| 🔥 ⭐ 💤 | must-know, likely, if time |

On a notes page, a priority tag 🔥 ⭐ 💤 sits only at the end of a topic heading, never on a sub-heading or in a story line, so the index shows it only there. The home page's line may point to the 🔥 topics, and a sticker with the same picture goes by its place (see stickers.md).

Stickers are Google's Noto animated emoji at one fixed address, `https://fonts.gstatic.com/s/e/notoemoji/latest/{code}/512.gif`, where `{code}` is the emoji's code, such as `1f389` for the party popper. Nothing is searched or downloaded. Use only the sticker codes in stickers.md; never guess a code or use another address.

Where stickers go:

- as the icon of the plain "done" box at the end of each topic (the default). In a serious topic (voice.md, "Serious topics"), use the check mark (`2705`) and keep party words out of the box.
- as the icon of the home page
- now and then, small in a narrow column beside a single line at the end of a section; never in a serious topic

Where they never go: large on their own line, or anywhere inside an explanation.

## Markup patterns

Write every block in the forms below, with a blank line between blocks. The words are examples; the emojis, tags and attributes are fixed. Use no tag the connector's guide does not list: other HTML tags are saved as literal text.

### The 📝 line

```text
📝 Written from your slides and past papers.
```

### Index

```text
<toggle heading="h2">
📑 Index

<table-of-contents />
</toggle>
```

### Headings

Only the tag form takes a colour. The title goes on its own line between the tags.

```text
<h2 color="blue">
💧 Osmosis 🔥
</h2>

<h3 color="blue">
🩸 Cells in different solutions
</h3>
```

A markdown heading (`## Title`) is never coloured, and a `{color="blue"}` after it is saved as part of the title. Use neither.

### Callouts: the two boxes and the "done" box

The body goes on the lines between the tags, with no blank line touching either tag.

```text
<callout icon="🧠" color="blue_bg">
<b>TL;DR:</b> water moves through a partially permeable membrane toward the more concentrated solution, where the water potential is lower. It stops when the water potentials are equal.
</callout>

<callout icon="🚨" color="red_bg">
<b>Exam alert:</b> say <b>partially permeable membrane</b> and <b>water potential</b>. "Water goes where the salt is" on its own loses marks.
</callout>

<callout icon="https://fonts.gstatic.com/s/e/notoemoji/latest/1f389/512.gif">
<b>Osmosis: done.</b> Grab a glass of water, you earned it.
</callout>
```

The "done" box never takes a `color` attribute, and no other callout is used.

### Coloured words

Colour goes on a span inside the text, never on the block itself. For a bold coloured word, `<b>` goes outside the span.

```text
You salt cucumber slices and ten minutes later they sit in a puddle 🥒 The salty film outside has a lower water potential than the cells, so water leaves them through their membranes. <span color="pink">Water flows from more free water to less.</span>

<b>Exam-ready definition:</b> <b><span color="yellow">Osmosis</span></b> is the net movement of water molecules from a region of higher <b><span color="yellow">water potential</span></b> to a region of lower water potential through a <b><span color="yellow">partially permeable membrane</span></b>.

- Red blood cell in pure water → <span color="green">water rushes in and the cell bursts</span>
- Red blood cell in very salty water → <span color="green">water rushes out and the cell shrivels</span>

💡 <b>Remember it:</b> <span color="pink">Water potential: water flows high to low.</span>
```

### Quiz toggle

The question is the toggle's title line; the answer follows a blank line. No colour.

```text
<toggle>
❓ A plant cell sits in pure water. Does it burst like a red blood cell?

<b>No.</b> Water rushes in, but the cell wall pushes back, so the cell just goes firm (turgid).
</toggle>
```

### Picture with a caption

`IMAGE_SOURCE` stands for the source the upload returned. The line stands alone, with a blank line above and below, under the text it explains. For picture first, use the next pattern instead.

```text
<image source="IMAGE_SOURCE">Water crossing the membrane toward lower water potential</image>
```

### Picture beside the opening

For picture first (see "The look"): the opening in the wide left column, the picture with its caption in the right one. Keep both `ratio` values. Inside a column, blocks keep their usual forms, with a blank line between them.

```text
<columns>
<column ratio="55">
<callout icon="🧠" color="blue_bg">
<b>TL;DR:</b> water moves through a partially permeable membrane toward the more concentrated solution, where the water potential is lower. It stops when the water potentials are equal.
</callout>

You salt cucumber slices and ten minutes later they sit in a puddle 🥒 The salty film outside has a lower water potential than the cells, so water leaves them through their membranes. <span color="pink">Water flows from more free water to less.</span>

<b>Exam-ready definition:</b> <b><span color="yellow">Osmosis</span></b> is the net movement of water molecules from a region of higher <b><span color="yellow">water potential</span></b> to a region of lower water potential through a <b><span color="yellow">partially permeable membrane</span></b>.
</column>
<column ratio="45">
<image source="IMAGE_SOURCE">Water crossing the membrane toward lower water potential</image>
</column>
</columns>
```

### Sticker beside one line

Now and then, at the end of a section: the sticker in its own column beside one short line. Keep both `ratio` values: without them the columns are equal and the sticker fills half the page. The sticker has no caption, so the brackets stay empty.

```text
<columns>
<column ratio="85">
<b>Half the unit done.</b> Stretch, drink some water, keep going.
</column>
<column ratio="15">
![](https://fonts.gstatic.com/s/e/notoemoji/latest/1f389/512.gif)
</column>
</columns>
```

### Divider

```text
---
```

On its own line, with a blank line above and below. Without the blank line above, markdown can read the line of text over it as a heading.

### Table

A plain pipe table with no colour. Write a `|` inside a cell as `\|`. Maths in a cell is inline `$...$`, never display maths.

```text
| Solution outside the cell | Water moves | Red blood cell |
| --- | --- | --- |
| Pure water | in | bursts |
| Same concentration as inside the cell | no net movement | stays the same |
| Very salty | out | shrivels |
```

### Code

Name the language on the opening fence. A fence with no language is saved as JavaScript, so a block of plain text is labelled `plain text`. Notion saves `python` as `py`; both mean the same.

````text
```python
def average(values):
    return sum(values) / len(values)
```

```plain text
Average waiting time: 4.33
```
````

In a sentence, code, tags and addresses go in inline code: `List<int>`, `printf()`.

### Maths

Inline maths is `$...$` inside the sentence. Display maths has `$$` alone on the line above and alone on the line below. Never write `\(`, `\[`, or `$$` with anything else on its line.

```text
Water potential has two parts, $\Psi_s$ and $\Psi_p$.

$$
\Psi = \Psi_s + \Psi_p
$$
```

For chemistry, several aligned lines, matrices, the commands never to use and the formula card, see formulas.md.

### Link to another notes page

Inside text, point to another notes page with a mention. `PAGE_URL` stands for that page's address.

```text
Paging builds on <mention url="PAGE_URL">Unit 2: Memory</mention>, so read that first.
```

Never a markdown link `[text](address)` to a Notion page: Notion turns it into a mention anyway and drops your link text.

## Pages and links

- A `<page url="PAGE_URL">Title</page>` line on a page is a real sub-page of that page. You never type one: each page you create under a home page appears on it as such a line, in the order you created them. So create the unit pages in study order, then the cheat sheet, then study tips.
- Never leave out or rewrite a `<page>` line when changing a page. Notion deletes the sub-page of a missing line when deletion is allowed, and otherwise refuses the change with an error that lists the sub-pages.
- Between notes pages, use the mention pattern above.
- No outside address goes on a page (no web link, no source, no outside picture) unless the student asked for that link in their own message. Sources go in the closing reply.
- Never write a bare domain or address in a sentence: Notion turns it into a link. When an address or domain must appear as text, for example in a networking topic, put it in inline code: `example.com`.

## Reading a page back

What a page looks like when you read it through the connector, for example before an update:

- It comes wrapped: the page's address and properties, then the page itself between `<content>` and `</content>`.
- In ordinary text, Notion puts a backslash in front of `[ ] $ _ * < | { } ~` and doubles a backslash. Nothing is escaped in code or maths.
- To point at a place on the page (where to insert, or the part to replace), copy its text exactly as read, backslashes included. New text you write has none of those backslashes.
- An uploaded picture reads back with a new source and its caption on its own line. Keep every picture and every `<page>` line exactly as read.
- Some blocks come back in a different shape that means the same: a one-line heading on three lines, a `python` fence as `py`, a `plain text` fence as `txt`, a fence with no language as `javascript`, inline code as `<code>…</code>`, a markdown link to a Notion page as a mention. Leave them as they are.
