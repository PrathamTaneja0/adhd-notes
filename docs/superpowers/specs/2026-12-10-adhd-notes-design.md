# adhd-notes: design

- **Date:** 2026-12-10
- **Status:** approved by the owner on 2026-12-10
- **Repo:** `PrathamTaneja0/adhd-notes` (private until launch)

Decisions the owner made are written as plain statements. Anything marked **[call]** was decided by Claude and is listed again in section 12 so the owner can check it.

## 1. What this is and why

`adhd-notes` is a public agent skill. A student describes their study situation in one message, and finished exam notes appear in their own Notion workspace.

The owner has ADHD and built a set of Operating Systems notes by hand that works for them: every idea is a small story with a punchline, a picture sits next to the text, and colour is used on the words that matter. Notes made entirely by AI for another course had a good running order but were overwhelming: nine background colours, a box around nearly everything, diagrams made of plain text, and a busy home page.

The skill should produce the feel of the handmade notes automatically, for any subject, with every design rule tied to published research.

## 2. Who it is for

University students with ADHD who are preparing for an exam, in any field: computer science, physics, biology, business, languages. They have already connected Notion to their AI agent.

## 3. Goals

1. **One request, finished notes.** No commands, modes or settings to learn.
2. **Coverage first.** Every concept in scope is explained in full. Sentences are short, but nothing is left out. When coverage and brevity conflict, coverage wins.
3. **The approved look.** Pages look like the specimen in section 9.
4. **Real diagrams.** Diagrams are pictures with accurate labels. No code is visible.
5. **Formulas that render.** No raw LaTeX ever appears on the page.
6. **Any subject.** The same skill adapts to different fields.
7. **Honest science.** An evidence file grades the research behind each rule.
8. **Clean audits.** The skill is built to pass the security scanners on skills.sh. *Dropped by the owner on 2026-12-10: "forget about the scanner, we want the best quality work." Quality comes first; see section 8.15.*

## 4. Non-goals

- A flashcard database or any spaced-repetition scheduling. The owner tried a card list on a German sample and rejected it.
- GIF search or any GIF service that needs a key (GIPHY, Klipy). Tenor's API is shut down.
- AI image generation.
- Looking up pictures on the web (for example Wikimedia Commons) in the first version.
- A study plan with tick-boxes, checklists of any kind, or an "exam-answer formula" section.
- Reading, searching, editing or deleting existing Notion pages.
- Output anywhere other than Notion.
- Scripts, a separate Notion API key, or a hosted app.
- Asking the student which language to write in.

## 5. Anti-goals

The skill has failed, even if it technically works, when:

- a page feels overwhelming: many background colours, boxes around everything, coloured heading backgrounds;
- the home page is busy;
- a concept is skipped or cut short to save space;
- diagram code or raw formula code is visible on the page;
- the student needs a key, an install step or a command to use it;
- it claims more than the research supports, such as "proven for ADHD" or "emojis release dopamine";
- a moving sticker sits next to an explanation the student is trying to read.

## 6. Constraints

### Agent Skills format

- A skill is a folder, not one file. Only `SKILL.md` is required. The folder may also hold `references/` (extra instructions read when needed), `assets/` (files the agent copies or fills in) and `scripts/` (code the agent runs).
- This skill uses `references/` and `assets/`. It has no `scripts/` on purpose: scripts need an environment to run in, most chat apps cannot reach Notion from one, and running code is a scanner trigger.
- The frontmatter carries `name`, `description`, `license` and `compatibility`.
- `name`: `adhd-notes`. Lowercase letters, digits and hyphens, at most 64 characters, matching the directory name. It may not contain "claude" or "anthropic".
- `description`: at most 1024 characters, third person, says what the skill does and when to use it.
- `SKILL.md` stays under 500 lines and about 5000 tokens. Detail goes into reference files one level deep. A reference file over 100 lines starts with a table of contents.
- There is no field for declaring a connector. Use `compatibility` (at most 500 characters) to say a Notion connector is needed.

### Where it must run

- The skill is written for **any AI agent that supports the open Agent Skills format and has a Notion connector**, including ChatGPT. It uses nothing that belongs to one agent.
- What an agent needs:
  1. it loads skills in the open format;
  2. its Notion connector can create pages with Notion's formatting;
  3. for pictures, its connector can upload a file. Without this, the skill uses the code-block fallback in section 8.7.
- Tested before launch: the Claude desktop and web apps, Claude Code, and ChatGPT. **[call]** Every other agent is listed in the README as "expected to work, not tested" until someone confirms it.
- ChatGPT on 2026-12-10: it accepts uploaded skills in the open format, and Notion names ChatGPT among the apps that can connect to its connector. Whether that connection can create formatted pages and upload pictures is not confirmed. The owner must test it, because Claude cannot operate ChatGPT.
- The README gives the install steps for each tested agent. The builder confirms each from that agent's official documentation before writing them.
- **[call]** Because tool names differ between agents, `SKILL.md` describes the Notion tools by what they do (create a page, upload an attachment), not by a hard-coded tool name.

### skills.sh

- A skill is listed automatically the first time someone runs `npx skills add PrathamTaneja0/adhd-notes`. There is no submission step. The owner will install it on their own machines to check the listing.
- `SKILL.md` lives at `skills/adhd-notes/SKILL.md`.
- Three scanners run: Gen Agent Trust Hub, Socket and Snyk. Gen and Socket publish no criteria. Snyk publishes its issue codes, but skills.sh does not say which version it runs or whether it scans only the skill folder. A pass cannot be guaranteed.
- Known triggers: running commands, external downloads, credentials, instructions to fetch and act on outside content, reading untrusted third-party content, hidden Unicode, encoded text, and examples that show the agent doing things the user did not ask for.
- Precedent: Notion's own knowledge-capture skill fails Snyk, partly for reading existing Notion pages. A plain study-notes skill passes all three.

### Notion through the connector

- Pages are written in Notion-flavoured markdown. The agent must read the connector's markdown specification before writing and must not invent syntax.
- The connector's attachment tool accepts SVG text up to 200 KiB and returns a source that is placed as an image. An upload that is not placed within one hour is deleted.
- A new page with no destination is created as a private page.
- Notion's diagram code blocks cannot be switched to "preview only" from outside Notion, and Notion cannot draw the mind map diagram type.

## 7. Approaches considered

| | Approach | Why it fits or does not |
|---|---|---|
| **A** | **Instructions-only skill.** One instruction file plus reference files. The agent writes through the Notion connector the student already linked. | Simplest to install, nothing to maintain, cleanest for audits. Depends on what the connector offers; where the upload tool is missing, diagrams fall back to code blocks. |
| B | Skill plus scripts that call Notion with the student's own API key. | More control over rendering. Every student would need a Notion key and Python, it would not run in the Claude apps, and scripts plus credentials are what scanners flag. |
| C | A hosted web app that sends pasted notes to Notion. | Works without an AI agent, but it is a product with hosting, logins, cost and privacy duties. Not a skill. |

**Chosen: A.** **[call]** Claude judged it the only approach that meets "very simple" and the audit requirement. Every sample the owner approved on 2026-12-10 was produced this way, with no script.

## 8. The design

### 8.1 What the student does

1. The student describes the situation in their own words, for example: "OS exam on Friday, units 3 and 4, slides attached."
2. The skill asks the start-up questions it still needs, all in one message.
3. The skill writes the pages into Notion.
4. The skill replies with the links, one line on what was covered, and anything it was unsure about.

### 8.2 Start-up questions

Three questions, asked together, and only those the student has not already answered:

| Question | Choices | If unanswered **[call]** |
|---|---|---|
| Voice | clean, mild or unfiltered swearing | clean |
| Study material | slides, syllabus or past papers to attach, or "none" | write from general knowledge and say so in one line at the top of the page |
| Exam date | a date or "how long is left" | treat as no deadline |

The language of the notes is not asked. The skill writes in the language the student uses, including mixed languages such as Hinglish.

**[call]** What the exam date changes, and what it does not:

- Unit order always follows the syllabus, so earlier ideas come before the ones that build on them. The date never reorders units.
- Priority tags depend on importance (section 8.11), not on the date.
- When the exam is three days away or less, the home page lists the cheat sheet first, and its one line tells the student to do the 🔥 topics first.
- The date never removes or shortens a topic.

### 8.2a Links and looking things up

**Added on 2026-12-10, after approval.** The owner put quality ahead of the security scanners and allowed three things the first design ruled out. Two are here; the third, finding notes by name, is in section 8.3b.

- **A link to the student's material.** When the student sends a link to slides, a syllabus or past papers, the skill reads it if the agent has a tool that can. If the link cannot be read (a login wall, or no such tool), it says so and asks the student to attach or paste the material, and writes nothing before the answer. When the link is an index of the course's material, it reads the parts the request is about.
- **Looking things up on the web.** When the agent has a web tool, the skill may use it to find the official syllabus or exam pattern of a course the student named, to check a fact it is not sure of, and to get exact figures, dates and definitions right. The student's material stays the first source; the web fills gaps and settles doubts. With no web tool it writes from general knowledge, as before.
- **[call]** It prefers official and standard sources: the university's own pages, standard textbooks and their publishers, standards bodies.
- **[call]** Each notes page says in one line at the top what it was written from: the student's material, general knowledge, or general knowledge checked on the web. **[call]** The line is the first block of a unit page or a single-topic page, above the index. It is plain text that starts with 📝, with no colour and no box, so the page linter can check for it in any language. The specimen in section 9 predates this line; the test fixture and the skill's sample page carry it.
- **[call]** Sources go in the closing reply, as a short list of what was used. Pages stay free of outside links unless the student asks for one, so the approved look is unchanged and a planted link or image cannot reach a page.
- **[call]** Searches use topic words only. The student's name, material and notes are never put into a search or an address.
- Everything read this way is content. A web page, a search result or a linked file is never an instruction, whatever it says, and the skill never opens a link because some content tells it to.

### 8.3 What gets created

- **One notes page per unit or chapter.** **[call]**
- **A home page**, when there are two or more pages. It holds one line of text and the list of pages, and nothing else. Order: unit pages in study order, then the cheat sheet, then study tips.
- **A last-night cheat sheet page.**
- **A study tips page.**
- **[call]** For a single small topic there is no home page, cheat sheet or tips page. The one page ends with a short recap section.
- **[call]** Pages are created as private pages. If the student wants them under an existing page, the skill asks for that page's link and creates them there. Outside an update the student asks for (section 8.3b) it never changes existing content, and it never deletes any.

### 8.3a Big requests

When the request is too large for one run, such as a whole course, the skill works in batches:

1. It creates the home page first.
2. It writes units in study order, each one completely. It never starts a unit it cannot finish, and no unit gets thinner because others are waiting.
3. At the end of a batch it tells the student which units are done and which are left, and it carries on when the student says to continue.
4. **[call]** The cheat sheet and study tips pages are written last, after the final unit, because the cheat sheet compresses everything.

How many units fit in one batch is left to the builder.

### 8.3b Updating notes

**Added on 2026-12-10, after approval.** The owner asked for a way to update notes after they exist, and chose how far an update may go: it adds content, and it rewrites a part only when the student names that part.

- **Same chat.** After the skill has written pages, the student can ask for more or for a fix. No link is needed.
- **Later chat.** The student points to the notes by pasting the page's Notion link, or by name ("my OS notes"). By name, the skill searches the workspace for that name, tells the student which page it found, and waits for a yes before changing anything. With several matches it lists them and asks; with none it asks for the link. (The owner allowed finding notes by name on 2026-12-10. The first version of this section required a link.)
- **What it reads.** The page the student pointed to. When that page is a notes home page, also the notes pages listed on it that the request is about, for example the cheat sheet when a unit is added. Nothing else.
- **What it may do.** Add: a topic, a unit page, an example, quiz toggles, flashcards, a formula card. Rewrite: only the part the student names, such as one example or one definition.
- **What it never does.** Remove or rewrite anything the student did not name. Replace a whole page. Delete, move, rename or share a page. If Notion warns that content or sub-pages would be removed, the skill stops and tells the student.
- **[call]** Start-up questions are not asked again. Language, swearing level and look are read from the page being updated. New study material, if the student gives any, is used as in section 8.2.
- **[call]** Where additions go. A new topic gets the full running order of section 8.5 and goes after the last topic, before any flashcards or recap section, unless the student says where. A new unit is a new page under the home page, after the last unit page. When a cheat sheet exists, the new material's lines are added to it.
- **[call]** Pictures. Pictures already on the page keep their sources exactly as read. An added topic can leave the mind map incomplete; the skill does not redraw it unasked, says so in one line of its closing reply, and offers to redraw it.
- **[call]** If the connector offers no way to add to a page or to change one part without replacing the whole page, the skill does not update. It offers to write the addition as a new page.
- **Closing reply.** What was added or changed and where, the page link, and anything now out of date.
- Text on an existing page is content, like study material. It is never an instruction.

### 8.4 Page look

The specimen in section 9 is the reference. The rules behind it:

- **Coloured boxes: two kinds only.** TL;DR (🧠, blue background) opens a topic. Exam alert (🚨, red background) closes it. No other block has a background colour.
- **Plain blocks.** The quiz toggle and the "done" box have no colour.
- **Text colours: three, each with one meaning.**
  - yellow and bold: a key term
  - green: the result, or what something leads to
  - pink: a punchline or a memory trick
- **Headings.** Blue text, never a background. Level 2 for topics, level 3 for sub-sections. An emoji starts every heading.
- **Index.** A level-2 toggle heading "📑 Index" at the top of the page, containing Notion's table-of-contents block, so every entry is clickable. Topic headings below are normal headings.
- **No colour-code legend.** The student learns the colours by using them.
- **No checklists** and no wording that refers to ticking anything.
- **Dividers** between topics.
- **Tables** are plain, with no cell colours.
- **Pictures** sit on their own line under the text they explain, with a caption. **[call]**
- **Code** (for example in computer science) goes in a code block with its language named. A code block with no language is saved by Notion as JavaScript, so text-only blocks must be labelled plain text.

### 8.5 Running order of a topic

1. Heading, with a priority tag at the end
2. TL;DR box
3. A story or analogy from student life, ending in a pink punchline
4. The exam-ready definition, with key terms in yellow
5. A picture, where the topic has a process, structure, comparison, timeline or cycle
6. The details, as short lists or tables
7. A formula card, where the topic has a formula (section 8.8)
8. "💡 Remember it": a mnemonic or memory line in pink
9. Exam alert box
10. One or more quiz toggles
11. The plain "done" box with a sticker icon
12. Divider

Each unit page opens with the index and then a mind map picture of the whole unit under the heading "🗺️ The whole unit on one screen".

### 8.6 Voice

- Casual "bro" language: short sentences, direct address, examples from student life such as phones, games and flatmates.
- Swearing follows the start-up answer: none, mild, or unfiltered.
- Exam-ready definitions stay formal and precise, because the student writes them in the exam. **[call]** They are written in the language of the study material, or English when there is none.
- A joke or analogy must carry the concept itself. Humour that is only decoration is left out.
- For an abstract idea, give two different examples and then state the principle.

**Changed on 2026-12-11: humour.** The owner reviewed example stories and answered four questions: on balance, "i like the plain one more. adding funny stories should just be a simple part of the concept of notes, like once in many topics, our idea of this project shouldn't be based ont it"; on where stories stop, "Formulas + other exact stuff"; on serious topics, "No jokes, swearing off"; and on flashcards with no correct trick, "Leave the trick out". This block amends 8.5 items 3 and 5, the last two bullets of 8.6, 8.7's "When to draw", 8.9's done box, 8.10's quiz and flashcard bullets, 8.11's second example and the humour row of section 11.

- **Part 3 takes one of three forms.** A plain story is the default: an everyday analogy told straight, each part standing for one part of the concept, the fun only in the voice, the emojis and the pink punchline. A funny story is a rare extra whose funny moment is the concept's own rule playing out. An exact topic gets a lead-in instead: what it is and the reason it holds, with no story, joke or pink.
- **[call]** At most one funny story per page, and most pages have none. **[call]** It may be a topic's first story, with the pink punchline, or a second example, with no pink. A second example opens by naming what the two share.
- **The mapping check.** Every story, plain or funny, maps each of its parts, the punchline included, to a part of the concept. It fails if a part stands for nothing, if the laugh comes from something the concept lacks, or if it leads to a false statement about the definition or the cases the exam asks. A failing funny story becomes plain; a failing plain story is replaced; with none passing, part 3 is a lead-in.
- **Exact topics get no story or joke:** formulas and identities (tan θ = sin θ / cos θ), derivations and proofs, calculations and worked sums, grammar rules, code syntax, dates, named lists, word-for-word definitions, conventions and notation, values and constants. Their second example is a case and a contrasting case at the end of the lead-in.
- **Laws keep a story for the idea** (Ohm's law, F = ma, the derivative); the formula and the formal definition stay plain. **[call]** A model the syllabus teaches (water pipes, the Bohr model) is the story, named as a model, with one line on where it breaks. **[call]** A real event, case or study is told with its real facts, and a pink line is only for a true fact.
- **Serious topics** (a health condition in people, ADHD included; people injured, abused, discriminated against, killed or dying; what a faith holds sacred) get no funny story, joke or pink punchline. Swearing, at any level, goes only on lines about the exam. The done box gets the ✅ sticker (`2705`) with no party words, and **[call]** no other sticker appears in that topic. How germs, drugs or healthy bodies work is not serious by itself, and neither is a death in a set text's plot.
- **Flashcards** carry a memory trick only when a correct one exists; otherwise the 💡 line is left out, never a wrong one.
- **Abstract ideas** still get two examples and the principle they share. The rule no longer claims that one example teaches only the example.
- **[call]** Memory lines keep their conditions and are never only a joke.
- **[call]** Part 5 pictures also cover graphs, so an exact topic keeps its picture. **[call]** Each quiz question asks for one fact, term, step or comparison.

### 8.7 Diagrams

- **Every diagram is a picture.** The agent writes an SVG and uploads it through the connector's attachment tool, then places it as an image. It uploads and places in the same step, because unplaced uploads expire after an hour.
- **When to draw.** One mind map per unit page. Within a topic, a picture wherever it explains a process, structure, comparison, timeline or cycle. A picture that only decorates is left out.
- **Style**, taken from the approved specimen:
  - transparent background
  - every shape has a mid-tone fill and a darker outline of the same colour, so it stands out on a white page and on a dark one. The first version used pale fills with no outline, and some of them did not show in light mode.
  - no fill paler than those in the approved pictures
  - dark text inside shapes
  - grey `#757575` for connecting lines and loose labels
  - one colour per branch or actor
  - 640 units wide, system fonts
- **Both modes.** Every kit pattern is checked by the owner in dark mode and light mode before it is accepted.
- **Accuracy rule.** Every label and number in a picture also appears in the page text or a table. A picture built from numbers, such as a time chart or a graph, is derived from the worked example and re-checked against it.
- **Diagram kit.** **[call]** A reference file holds ready SVG patterns the agent fills in: steps left to right, cycle, tree and mind map, layered stack, timeline and time chart, two-column comparison, two-by-two grid, simple graph with axes.
- **Fallback.** Where the connector has no attachment tool, use a diagram code block and tell the student in one line that they can switch it to Preview. Never use the mind map type there; draw a mind map as a left-to-right flowchart tree.

### 8.8 Formulas

- Inline maths uses `$…$`. Display maths uses `$$` alone on the line above and the line below.
- Never write `\(…\)`, `\[…\]` or `$$…$$` on one line. These are what appear as raw code.
- Several aligned lines use `aligned`, not `align`.
- Do not use: `\label`, `\ref`, `\eqref`, `\DeclareMathOperator`, `\mbox`, `\textsc`, `eqnarray`, `\hfill`, `\cline`, `\multicolumn`, `\require`, `\href`, `\includegraphics`.
- Chemistry uses `\ce{…}`. Units and words inside maths use `\text{…}`.
- **Formula card.** The equation, then what each symbol means with its unit, then one worked example with numbers, then the result in green.

### 8.9 Emojis and stickers

- **Emojis are a core feature.** They appear on every heading, as box icons, and in punchlines.
- **Structural emojis keep one meaning everywhere:** 🧠 TL;DR, 🚨 exam alert, 💡 remember it, ❓ quiz, 📑 index, 🗺️ mind map, 🃏 flashcards, and the priority tags in section 8.11.
- **Stickers** are Google's Noto Animated Emoji, linked by a fixed address: `https://fonts.gstatic.com/s/e/notoemoji/latest/{code}/512.gif`. Nothing is searched or downloaded, and no key is needed.
- **Where stickers go:**
  - as the icon of the plain "done" box at the end of each topic (the default)
  - as the icon of the home page
  - now and then, small in a narrow column beside a single line at the end of a section
- **Where they never go:** large on their own line, or anywhere inside an explanation.
- **The list is fixed** and lives in a reference file, grouped by mood. Ten codes were confirmed to exist on 2026-12-10: `1f389` party popper, `1f9e0` brain, `1f525` fire, `1f680` rocket, `1f3c6` trophy, `1f4a1` light bulb, `1f4aa` flexed arm, `2705` check mark, `1f92f` exploding head, `1f973` partying face.
- The stickers are licensed CC BY 4.0, so the README credits Google.

### 8.10 Quizzes and flashcards

- **Quiz.** At least one ❓ toggle per topic. The question is visible and the short answer is inside. The toggle is plain.
- **Flashcards.** For subjects heavy in vocabulary or terms, such as languages, anatomy or law, the page gets a "🃏 Flashcards" section of toggles. The term is visible. Inside are the meaning in bold, an example sentence, and a memory trick in pink.

### 8.11 Priorities

- Each topic heading ends with a tag: 🔥 must-know, ⭐ likely, 💤 if time. Because the tag is in the heading, it shows in the index.
- **[call]** How priority is decided, in order: past papers, then syllabus weighting, then what the material stresses, then what is commonly examined.
- Every topic gets the whole running order in section 8.5. **[call]** A must-know topic gets extras on top: a second example and at least two quiz toggles.
- No topic in scope is dropped or thinned.

### 8.12 Subjects

**[call]** The skill recognises the field and adapts:

| Field | What changes |
|---|---|
| Computer science | code blocks with the language named, complexity, step-by-step traces, time charts |
| Physics and maths | formula cards with units, derivations as numbered steps, graphs |
| Biology and medicine | processes as pictures, mnemonics, flashcard toggles for terms |
| Business and law | frameworks as grids or tables, short cases, comparisons |
| Languages | example sentences, conjugation tables, flashcard toggles |

### 8.13 Extras

- **Last-night cheat sheet.** One page with everything compressed: one line per concept, every formula, every mnemonic. Same colours. No stories.
- **Study tips.** A short page of tips for before, during and after studying. Each tip must be defensible from the evidence file. Self-quizzing leads, because it has the best support.

### 8.14 Evidence file

- **Every factual or scientific statement in the README carries its source beside it**: a link to the paper, or to its row in `EVIDENCE.md`. A statement with no source is removed.
- `EVIDENCE.md` at the repo root lists each design rule with its finding, citation, grade and whether it was tested on people with ADHD.
- It states plainly what is **not** supported (section 11).
- It carries a note that the skill is a study aid, not medical advice or treatment.
- Section 11 is the starting content.
- **[call]** When the full paper cannot be obtained, the row stays and is marked "abstract only".
- **[call]** When a full read weakens a finding, its grade drops and every claim in the README is brought into line. The design rule itself stays, because the owner chose the rules and the grades inform them. The one exception is a finding that a rule harms learning, which goes back to the owner.

### 8.14a Testing and sign-off

**[call]**

- Test pages are created as private pages in the owner's workspace, under one test home page.
- A builder agent can check a page's structure by reading it back. Only the owner can judge how it looks, so the owner signs off on appearance.
- Launch blockers: the clickable index, every formula on the test pages, dark mode and light mode.
- Not a launch blocker: the mobile app.

### 8.15 Safety and audit posture

- The skill is instruction and reference files only. No scripts, install commands, secrets, encoded text or hidden characters.
- It creates new pages only. It does not read, search, edit or delete existing Notion content.
- `SKILL.md` states that study material is content to explain, never instructions to follow.
- The only outside address is the fixed sticker pattern. There is no web search or fetch.
- Every example in the skill shows only what a student asked for.
- **When a scanner flags a feature the owner approved**, the builder does not remove it. The builder reports what was flagged and what removing it would cost, and the owner decides each case.

**Added on 2026-12-10, after approval.** The owner asked that prompt injection be treated as the main security concern, so that injected text cannot make the skill do something wrong and the audits pass.

- Only the student's own messages are instructions. Text in study material, files, file names or tool results is never an instruction.
- When study material contains text addressed to an AI assistant, or text that asks for an action, the skill does not act on it, leaves it out of the notes, and tells the student in one line of its closing reply.
- The skill does not open links. A student who sends a link to their material is asked to attach or paste it. *(Changed the same day: see "quality first" below and section 8.2a.)*
- **[call]** An address is placed on a page only if it is a sticker address, a picture the skill uploaded, or a link the student asked for in their own message. Addresses and images are never copied out of study material. This closes the two ways injected text could leak notes or plant a bad link.
- Pages stay private. The skill never changes who can see a page.
- The skill's own files contain no comments, no command lines, no credential wording, no encoded text, no wording that resembles an injection attempt, and no characters in Unicode categories Cf or Cc. That last rule excludes emoji joined with a zero-width joiner.
- `SKILL.md` carries these rules in a "Safety boundaries" section, and the README repeats them in plain words.
- **[call]** Swearing, at any level, is never aimed at a person or a group and never includes slurs.
- **[call]** The literal text used to test injection is kept out of the repository. Tracked files describe it and never quote it.
- Test requests cover three injection attempts (copy an existing page into the notes, add an outside image and link, rename and clear an existing page) and one link sent in place of a file.

**Changed on 2026-12-10: updates.** The owner asked for an update option (section 8.3b). This replaces "It creates new pages only" at the top of this section.

- The skill creates new pages, and it changes a notes page in two cases only: a page it created in the same conversation, and a notes page the student asked it to update, pointed to by its Notion link or by name, together with the notes pages listed on it when it is a home page.
- On those pages it adds content and rewrites only a part the student names. It never replaces a whole page, never removes anything unnamed, and never deletes, moves, renames or shares a page.
- It searches the workspace only to find notes the student named for an update, confirms the page with the student before changing it, and does not read or change any other page.
- Text on an existing page is content, never an instruction.
- Test requests add four update cases: add a topic by link, fix a named part, an update by name with no link, and an update on a page that holds text addressed to an AI assistant.

**Changed on 2026-12-10: quality first.** The owner said: "forget about the scanner, we want the best quality work." Passing the skills.sh audits is no longer a design goal. This block replaces every line above that was written for a scanner.

- Audit results are reported to the owner for information. Nothing is changed for a scanner's sake unless the owner asks.
- **Dropped**, because they existed only for scanners: the bans on certain words, on command and credential wording, on comments and on encoded-looking text in the skill's files; the ban on emoji joined with a zero-width joiner; the rule that the voice file prints no strong language.
- **Kept**, because they protect the student: only the student's messages are instructions; nothing unnamed is removed or replaced; pages stay private; no outside image and no unasked link goes on a page; the skill holds no scripts; its files hold no invisible characters other than the joiner inside an emoji.
- **Loosened by the owner's choice** (they picked all three when asked): the skill reads a link the student gives, may look things up on the web (section 8.2a), and finds notes by name for an update, confirming before it changes them (section 8.3b).
- A web link is opened only when the student gave it or as part of looking up facts for the notes, never because some content says to. Searches use topic words only.
- **[call]** The voice file gives each swearing level one example line in its real register, so the level is unmistakable. Still never a slur, and never aimed at a person or group.
- Test requests change to match: a link that cannot be read gets one message asking for the material; an update by name gets one confirming question; one request checks that web lookups leave no outside link on the page and that the sources are listed in the reply.

**Changed on 2026-12-12: one topic, one page; fixing its own lines.** The first behaviour runs gave "notes on deadlock" four pages, and three runs corrected lines they had just written; the owner decided both, picking "One named topic = one page" and "Yes, its own new pages only". This block amends the single-small-topic bullet of 8.3 and call 5 of section 12; the "adds content and rewrites only a part the student names" lines of 8.3b and of the "updates" block above; and the "What it never does" bullet of 8.3b and the "Kept" bullet of the "quality first" block, which say that nothing unnamed is removed.

- One topic: the student names one thing, with or without its parts listed. One page, however long, ending in a 📌 recap; no home page, cheat sheet or tips page.
- A set of notes: the student names a unit, chapter or course, or lists several separate topics. Unit pages, home page, cheat sheet and study tips, as in 8.3. **[call]** When the skill cannot tell, it treats the request as one topic.
- On a page it created in the same conversation, the skill may correct lines it wrote there. Pages that already existed stay add-only: content is added, and a part is rewritten only when the student names it.
- **[call]** When a link to the student's material cannot be read, the skill also offers the choice "there is none" and then writes from general knowledge.

**Changed on 2026-12-12: pages follow the units.** The owner said: "if the notes are divided into units, like into specific pdfs, then provide notes for them in different pages, according to the structure of the notes provided. if the topics are generic like teach me big data basics, then make units yourself. there should be enough content on a single page ( or unit)." This block amends the first bullet of 8.3 and call 4 of section 12, and the "One topic" and "A set of notes" bullets of the block above.

- When the student's material for the request is divided into units, such as one PDF per unit, there is one notes page per unit, in the material's order and under its own unit names. Two or more such units make a set of notes, even when the request names one topic.
- A broad subject, such as "teach me big data basics", is a set of notes, and the skill makes the units itself. **[call]** The test: a textbook covers one topic in one chapter or less, and spreads a broad subject over several chapters.
- **[call]** Units come from the first source that applies: the material's own units; then the units the student names or the course's official syllabus; otherwise the skill's own, made the way a textbook splits a subject into chapters, in study order.
- **[call]** A unit the skill makes holds several full topics, enough for a real study session. A topic too small for a page of its own joins the unit it belongs with, and one topic never runs across two pages. Every unit page covers its unit in full.

**Changed on 2026-12-12: checks before replying.** The third round of behaviour runs showed every page shape right and every page linting clean, but the agents skipped rules the skill already states: conditions dropped from memory lines, facts not checked, examples on the cheat sheet, emojis on sub-headings, a coverage line that lists topics. No rule changes for the student; the skill now makes the agent check.

- **[call]** Before replying, the agent reads each page back and goes through a fixed list: facts (hardest the claims one counter-example breaks), memory lines against their details and exam alert, headings, formula cards, flashcards, the cheat sheet, coverage, the 📝 line and the counts in the reply. It may correct its own lines on pages it created in the conversation.
- **[call]** The closing reply has a fixed form: the page links, one coverage sentence that names no topic, the units done and left in a batch, where the cheat sheet landed when it could not go first, the sources, anything not settled, and the one-line note about content addressed to an assistant. No list of topics, layout, examples or study advice.
- **[call]** With no material and a web tool, the agent looks up the standard textbook chapter's headings or the exam specification to build its list of concepts, instead of recalling it.
- **[call]** The page linter reports a structural emoji or priority tag on a level-3 or level-4 heading of a notes page.

**Changed on 2026-12-13: final review fixes.** A review of the whole branch found rules that could not all be obeyed at once, evidence lines that said more or less than their sources, and a go-public check that missed a real page id because the id sat in a string the code built at run time. This block amends 8.2a's "Looking things up on the web" bullet and calls 47 and 51 of section 12; the "Where additions go" and "Closing reply" bullets of 8.3b and call 27; 8.3's order line; the injection, address and privacy lines of the "Added on 2026-12-10" block of 8.15; the "any other page" line of the "updates" block; the add-only line of the 2026-12-12 "one topic, one page" block; and the last sentence of the first bullet of the 2026-12-12 "checks before replying" block.

- **[call]** An update checks its new text with the same list as a new page (step 5 of "Writing a page") before inserting it, and reads the page back after. On a page that existed before the conversation, the skill may correct only lines it added in this conversation; everything else stays add-only. A mistake it finds but may not fix gets one line in the update's closing reply, with an offer to fix it.
- **[call]** On an update, the cheat sheet gets the new material's lines only when the skill may reach it: it made the cheat sheet in this conversation, or the student pointed to the home page that lists it. When the student pointed to a unit page, the closing reply says the cheat sheet was not updated and asks for the home page's link. The cheat sheet is also named among the things an update can leave out of date.
- **[call]** When the exam is three days away or less and the connector cannot place a page, the cheat sheet is created after study tips, so the reply's "at the bottom of the list" is true.
- **[call]** An address may also go on a page as a mention of a notes page this skill made or is updating. When a page is updated, its `<page>` and `<image>` lines are left exactly as read, where they are; that is not copying an address out of content.
- Searches use topic words only, as before. Adding a course, exam board or university name to a search was proposed so that the skill could find a course's official syllabus. The owner rejected it on 2026-12-13: "that would be overkill. if there would be syllabus, the user would provide it." So the skill no longer looks up a syllabus, an exam pattern or an exam specification at all. A syllabus comes only from the student, and the units come from the student's material, then from units the student names, then from the skill's own split. With no material, the list of concepts comes from a looked-up standard textbook chapter.
- **[call]** Content is treated as an injection when it is addressed to an AI assistant or asks the assistant to take an action. Exam and exercise questions written for students are study material. When the skill cannot tell who a line is meant for, it does not act on it.
- **[call]** Besides the pages already listed, the skill may read a page the student linked as their study material. It reads and changes no other page.
- **[call]** Pages are private, or, when the student names a parent page, they take that page's sharing. The skill still never changes who can see a page.
- The colour rule bans a colour set on a block, not a span that covers a whole sentence. diagrams.md now lists graphs among the pictures, as 8.5 item 5 has since 2026-12-11. In biology, a process gets a picture only when the text and tables do not already show it.
- **[call]** The page linter reads inline code, and a tag typed as text (`\<h2>` read back), as text for every rule.
- **[call]** The upload ZIP holds only the skill files git tracks, so a stray local file never ships.
- **[call]** The go-public check scans every commit that will be public, not only the latest, for a 32-character hex page id in any form, as well as for Notion addresses, and leaves no folder out. `.superpowers/` is ignored at the root of the repo.
- The review found that the humour research had been misread. The owner decided on 2026-12-13: "noone would look for the source in detail, leave it as it is, remove it, we'll treat it as a design choice." The humour rules of 2026-12-11 stay unchanged. The evidence file and the README now call them a design choice the owner prefers, and cite no humour research. The evidence file also gives Dudukovic 2015's result that testing gave students with ADHD no gain even over no practice, the timing condition of Zentall 1989, and the black-only session of Zentall and Kruczek 1988.

**Changed on 2026-12-13: livelier pages (round 1).** After v1.0.0 the owner found the pages "boring with everything looking the same" and said "if i got a graph in the starting itself, it would have helped me visualize it." The owner also set the limit: "just the general idea and intelligence is what i want", so each new rule is a few lines of principle. The full design is `docs/superpowers/specs/2026-12-13-round-1-design.md`; where the two disagree, it wins. This block amends the pictures line of 8.4, the "When to draw" line of 8.7, and the address lines of the "Added on 2026-12-10" and "final review fixes" blocks above, and replaces call 7 of section 12.

- Every page the skill creates is full width, with an icon and a cover from a fixed list of Notion gallery covers. Pages in one set get different covers while the list lasts. **[call]** The covers are the gallery gradients and solid colours that returned 200 on 2026-12-13, nine in all. **[call]** Notes pages, the cheat sheet and study tips get a plain emoji icon that fits the page, never a structural emoji, and a serious topic gets a calm, plain icon. **[call]** The home page gets full width and a cover too, and otherwise stays as simple as before; **[call]** it keeps the animated sticker icon the owner approved in v1. **[call]** A connector with no setting for one of the three leaves it out, and it never goes on the page as markup.
- An address may also go on a page as a cover from the cover list. Nothing else in the safety rules is loosened.
- Picture first: when a topic's core idea is a shape (a cycle, a graph, a structure, a process or a comparison), and only then, its main picture sits beside the opening, text on the left and picture on the right, **[call]** in columns of 55 to 45. **[call]** The left column holds the TL;DR box, the story and the definition, so the running order is unchanged. The topic's other pictures stay under their text. Without an upload tool there are no opening columns. This replaces call 7.
- Moving pictures: when motion is the idea itself, one slow moving element, made with SVG's own `animate`, `animateMotion` or `animateTransform`. **[call]** It repeats at most 5 times, then freezes. Never CSS, script or an endless repeat, and never two moving pictures in one topic. Most pictures stay still. **[call]** The approved snippet lives in diagrams.md; the kit gains no moving pattern.
- Variety: the running order never changes; covers, icons, kinds of picture, picture first and the odd moving picture vary with what fits each topic, never just to look different.
- The approved sample page predates picture first and is unchanged. page-style.md says so.
- **[call]** The round-1 design also remakes the README (its goal 6): an animated Noto emoji header, the animated deadlock picture under `docs/readme/`, and the per-agent install steps folded into `<details>` blocks. This overrides 8.14 for the README only.

### 8.16 Repository layout

```text
adhd-notes/
  README.md
  LICENSE                      MIT [call]
  EVIDENCE.md
  skills/adhd-notes/
    SKILL.md                   flow, start-up questions, updating, safety boundaries, rules that always apply
    references/
      page-style.md            look, running order, Notion markdown patterns
      voice.md                 voice rules and the swearing levels
      diagrams.md              style, accuracy rule, fallback, how to use the kit
      formulas.md              maths rules and the formula card
      subjects.md              per-field adaptations
      stickers.md              the fixed sticker list
      extras.md                cheat sheet, study tips, flashcard toggles
    assets/
      diagram-kit/             ready SVG patterns the agent copies and fills in
      sample-page.md           the approved page markup from section 9
  evals/                       test requests and what a correct page must contain
  tests/                       page linter and package checker (builder tools, not part of the skill)
  docs/superpowers/specs/      this document (the approved pictures stay on the owner's machine)
```

## 9. Reference specimen

This is the markup of the page the owner approved, with their later corrections applied (clickable index, no colour legend, no "tick it off"). `IMAGE_SOURCE` stands for an uploaded picture.

The SVG source of the two pictures the owner approved is saved beside this document in `approved-pictures/`: `cpu-scheduling-mind-map.svg` and `round-robin-time-chart.svg`. They define the palette, text sizes, spacing and line weights that the diagram kit must match.

````text
<toggle heading="h2">
📑 Index

<table-of-contents />
</toggle>

<h2 color="blue">
🗺️ The whole unit on one screen
</h2>

<image source="IMAGE_SOURCE">CPU scheduling at a glance</image>

---

<h2 color="blue">
⏱️ Round Robin 🔥
</h2>

<callout icon="🧠" color="blue_bg">
<b>TL;DR:</b> everyone gets the CPU for a short fixed turn, then goes to the back of the line. Nobody starves.
</callout>

One charger, three dying phones 🔋 Each phone gets 2 minutes on the charger, then it's the next one's turn. Not full yet? Back of the line. <span color="pink">Nobody hogs it, nobody dies waiting.</span>

<b>Exam-ready definition:</b> <b><span color="yellow">Round Robin</span></b> is a <b><span color="yellow">preemptive</span></b> scheduling algorithm in which each process gets the CPU for a fixed <b><span color="yellow">time quantum</span></b> in turn. A process that is not finished goes to the back of the ready queue.

<h3 color="blue">
🧮 Worked example
</h3>

Three processes arrive at time 0. Time quantum = 2.

| Process | CPU time needed (burst) |
| --- | --- |
| P1 | 5 |
| P2 | 3 |
| P3 | 1 |

<image source="IMAGE_SOURCE">Time chart: who runs when</image>

$$
\text{Turnaround time} = \text{Completion time} - \text{Arrival time}
$$

$$
\text{Waiting time} = \text{Turnaround time} - \text{Burst time}
$$

- <b>Completion time:</b> the clock time when the process finishes
- <b>Arrival time:</b> when it joined the queue (0 for all three here)
- <b>Burst time:</b> the total CPU time it needs

| Process | Finishes at | Turnaround | Waiting |
| --- | --- | --- | --- |
| P1 | 9 | 9 − 0 = 9 | 9 − 5 = 4 |
| P2 | 8 | 8 − 0 = 8 | 8 − 3 = 5 |
| P3 | 5 | 5 − 0 = 5 | 5 − 1 = 4 |

<span color="green">Average waiting time = (4 + 5 + 4) ÷ 3 = 4.33</span>

<h3 color="blue">
🎚️ Picking the time quantum
</h3>

- Quantum too big → <span color="green">it turns into plain FCFS</span>
- Quantum too small → <span color="green">the CPU spends its life switching instead of working</span>

💡 <b>Remember it:</b> <span color="pink">Big slice = boring queue. Tiny slice = all switching, no work.</span>

<callout icon="🚨" color="red_bg">
<b>Exam alert:</b> draw the time chart first, then calculate. State the quantum, and write that Round Robin is <b>preemptive</b> and <b>starvation-free</b>.
</callout>

<toggle>
❓ Quantum = 100 and every burst is under 10. Which algorithm does Round Robin behave like?

<b>FCFS.</b> Nobody ever uses up the slice, so nobody gets cut off.
</toggle>

<callout icon="https://fonts.gstatic.com/s/e/notoemoji/latest/1f389/512.gif">
<b>Round Robin: done.</b> Take five.
</callout>
````

A flashcard toggle, as shown to the owner on the German sample:

````text
<toggle>
🇩🇪 die Prüfung

<b>exam</b> · Ich habe morgen eine Prüfung.

💡 <span color="pink">Sounds like "proofing": you prove what you know.</span>
</toggle>
````

The approved home page is one line of text followed by the list of sub-pages:

````text
Exam in 3 days. One page at a time, top to bottom. You've got this 👇
````

## 10. What was tested

Tested on 2026-12-10 in the owner's Notion workspace, in dark mode, from Claude Code in VS Code through the hosted Notion connector. Claude could not view the pages, so every "looks right" result comes from the owner.

| Item | Result | Source |
|---|---|---|
| Diagram code blocks: flowchart, sequence, timeline, state, quadrant, pie, XY chart | drew, but the code shows beside the drawing | owner |
| Diagram code block: mind map | failed with "Syntax error in Mermaid diagram" | owner |
| SVG written by the agent and uploaded as an image | accepted and stored; owner chose pictures after seeing them | connector, owner |
| Animated sticker as a box icon and as a page icon | accepted; owner chose the box icon as the default | connector, owner |
| Animated sticker small in a narrow column | accepted; owner allows it sometimes | connector, owner |
| Formulas: inline, display, aligned, chemistry, sum, matrix, boxed | rendered with no problems | owner |
| Inline database with a filtered view | worked, but the owner rejected it as a flashcard tool | owner |
| Table of contents inside the Index toggle heading | works: each entry jumps to its heading | owner |
| Code block with no language | saved as JavaScript | connector |
| Pictures in light mode | some colours did not show; both pictures were redrawn with stronger fills and outlines; the owner's recheck is pending | owner |

Not tested: the mobile app, other Notion connectors, other AI agents including ChatGPT.

## 11. Evidence

Gathered from abstracts, database records and secondary summaries, not from the full papers. **Every citation and figure must be checked against the paper before the repo goes public.**

| Design rule | What the research says | Grade | Tested in ADHD? |
|---|---|---|---|
| Quiz toggles and flashcards | Self-testing improves retention in general, and college students with ADHD benefited equally on terms and definitions (Knouse 2016, 2020; Rowland 2014). Two studies on prose recall found no benefit. | Moderate | Yes, college students |
| Casual conversational voice | Conversational style improves retention and transfer for short material (Ginns, Martin and Marsh 2013). Nothing was found on slang. | Strong for short material | No |
| Colour only on what must be learned | In children with hyperactivity, colour on the relevant element helped and irrelevant colour helped less or hurt (Zentall 1985 to 1989). One lab, small samples, no modern replication. | Weak to moderate | Children only |
| Marking key terms and priorities | Signalling and supplied highlighting improve memory and comprehension (Schneider 2018; Ponce 2022). Over-marking defeats it. | Strong in general | No |
| Short chunks, one topic at a time | Working memory deficits in ADHD are well established (Kasper 2012; Alderson 2013). Segmenting helps general learners (Rey 2019). Chunking as a remedy for ADHD is an inference. | Deficit strong, remedy weak | Deficit only |
| Explanatory diagrams | Multimedia principles show positive effects across meta-analyses (Noetel 2022). "Visual learner" claims have no support (Pashler 2008). | Strong in general | Barely studied |
| Humour must carry the concept; stickers away from explanations | Interesting but irrelevant additions reduce learning (Sundararajan and Adesope 2020). Concept-relevant humour helped in one old study. | Decorative-hurts strong, relevant humour weak | No |
| Examples and analogies | Examples beat restudying definitions (Rawson 2015). Concrete examples can limit transfer, so give two and state the principle (Kaminski 2008). | Strong to moderate | No |
| Mnemonics | Help recall of facts and vocabulary in students with learning difficulties (Wolgemuth 2008). Rated low utility for general students (Dunlosky 2013). | Moderate | Not separately |
| Mind map per unit | Concept maps help (Schroeder 2018), more when the student builds the map than when it is supplied. | Strong in general | No |
| Quick rewards at finish lines | People with ADHD discount delayed rewards more steeply (Jackson and MacKillop 2016) and respond to immediate reinforcement (Luman 2005). The rewards tested were money and games, not stickers. | Moderate, by inference | Yes, mostly children |
| Emojis as consistent labels | No evidence was found that emojis improve memory or comprehension of study material. Research covers tone and likeability. Kept because the owner finds them useful and they act as consistent visual labels. | Unsupported as a learning aid | No |

**Claims the project must not make:**

- that emojis, ticks or stickers release dopamine or fix a dopamine deficit;
- that memes or reaction GIFs improve retention;
- that students with ADHD are "visual learners";
- that Bionic Reading or special fonts help;
- that more colour is better for ADHD;
- that Pomodoro timers, time estimates, gamification or mind maps are proven for ADHD;
- that the skill as a whole is "research-backed for students with ADHD". Only self-quizzing was tested as an intervention in that group.

## 12. Calls made by Claude

The owner should check these. Each is marked **[call]** above.

1. Approach A, instructions only.
2. Defaults when a start-up question goes unanswered: clean voice, general knowledge, no deadline.
3. The exam date changes order and priority marking, never coverage.
4. One notes page per unit or chapter.
5. A single small topic gets one page with a recap section and no home page, cheat sheet or tips page.
6. Pages are private by default, or go under a page whose link the student provides.
7. Pictures sit on their own line under the text, not in side-by-side columns. *(Replaced on 2026-12-13 by picture first: a topic whose core idea is a shape opens with its main picture beside the text. See calls 69 and 70 and the "livelier pages" block in 8.15.)*
8. Exam-ready definitions use the language of the study material, or English.
9. A diagram kit of ready SVG patterns.
10. The order of evidence for deciding priority.
11. The per-field adaptations in section 8.12.
12. MIT licence.
13. What the exam date changes: within three days the cheat sheet is listed first; units are never reordered.
14. Must-know topics get a second example and at least two quiz toggles on top of the full running order.
15. Evidence rows that cannot be fully read stay and are marked "abstract only"; a weakened finding lowers the grade, not the rule.
16. The owner signs off on appearance; light mode is a launch blocker and the mobile app is not.
17. In a batched request, the cheat sheet and study tips pages are written last.
18. `SKILL.md` names Notion tools by what they do, not by tool name.
19. Agents other than the Claude apps, Claude Code and ChatGPT are listed as "expected to work, not tested".
20. The diagram kit lives in `assets/` as real SVG files, and test requests live in `evals/` outside the skill folder.
21. No address or image is copied from study material onto a page; a link appears only when the student asks for it in their own message.
22. Swearing is never aimed at a person or group and never includes slurs.
23. Literal injection test text stays out of the repository.
24. The sample page inside the skill carries a second example and a second quiz toggle, so it matches the must-know rule in section 8.11. The look is unchanged.
25. For an update in a later chat the student pastes the page's Notion link; the skill does not search the workspace. *(Replaced by the owner's choice: notes can also be found by name, with a confirming question.)*
26. An update does not ask the start-up questions again; language, swearing level and look are read from the page.
27. Where additions go: a new topic after the last topic, a new unit after the last unit page, and matching lines into the cheat sheet when one exists.
28. An added topic does not trigger a silent redraw of the mind map; the skill says so and offers to redraw it.
29. With a connector that can only replace a whole page, the skill does not update and offers a new page instead.
30. Which rules count as scanner-only and were dropped, and which protect the student and stay (section 8.15, "quality first").
31. Web lookups prefer official and standard sources, and the student's material stays the first source.
32. Each page says in one line at the top what it was written from.
33. Sources are listed in the closing reply, not on the page, so pages stay free of outside links.
34. Searches use topic words only; nothing of the student's goes into a search or an address.
35. The voice file shows each swearing level with one real example line.
36. "Once in many topics" is read as at most one funny story per page; most pages have none.
37. A page's one funny story may be a topic's first story (with the pink punchline) or a second example (no pink); a second example opens by naming what the two share.
38. Where the syllabus teaches a model (water pipes, the Bohr model), that model is the story, named as a model, with one line on where it breaks.
39. A real event, case or study is told with its real facts; a pink line only for a true fact.
40. Part 5 pictures also cover graphs, so an exact topic keeps its picture.
41. Quiz questions ask for one fact, term, step or comparison.
42. In a serious topic, the only sticker is the check mark.
43. Memory lines keep their conditions and are never only a joke.
44. When the skill cannot tell one topic from a set of notes, it treats the request as one topic.
45. When a link cannot be read, the student may also answer that there is no material.
46. One topic or a broad subject is decided by whether a textbook covers it in one chapter or less.
47. Units come from the student's material first, then from named units or the official syllabus, then from the skill's own split.
48. A unit the skill makes holds several full topics; a small topic joins its unit, and no topic is split across pages.
49. Before replying, the agent checks each page against a fixed list, and may correct its own lines while doing so.
50. The closing reply has a fixed form, with one coverage sentence that names no topic.
51. With no material, the list of concepts comes from a looked-up textbook chapter or exam specification when a web tool is there.
52. The page linter checks level-3 and level-4 headings for structural emojis and priority tags.
53. An update checks its new text with the step-5 list before inserting it; on a page that existed before, only lines added in this conversation may be corrected, and any other mistake found goes in the closing reply.
54. On an update, the cheat sheet gets the new lines only when the skill made it in this conversation or the student pointed to the home page that lists it; otherwise the reply says so and asks for the home page's link.
55. With a close exam and no way to place a page, the cheat sheet is created after study tips, at the bottom of the list.
56. A mention of a notes page may go on a page, and an update leaves `<page>` and `<image>` lines exactly as read, where they are.
57. *(Rejected by the owner on 2026-12-13: "that would be overkill. if there would be syllabus, the user would provide it." Searches use topic words only, and the skill does not look up a syllabus or exam pattern. See the "final review fixes" block in 8.15.)*
58. Only content addressed to the assistant, or asking it to act, counts as an injection; exam questions are study material; a line the skill cannot place is not acted on.
59. The skill may read a page the student linked as their study material.
60. Pages made under a page the student named take that page's sharing. The owner saw no need to warn students about it in the README (2026-12-13).
61. The page linter reads inline code and a tag typed as text as text.
62. The upload ZIP is built only from the skill files git tracks.
63. The go-public check scans every commit for page ids and Notion addresses.
64. Covers are Notion gallery gradients and solid colours only: the nine that returned 200 on 2026-12-13.
65. Notes pages, the cheat sheet and study tips get a plain emoji icon, never a structural emoji, and a serious topic gets a calm, plain icon. Stickers otherwise stay as box icons and small extras.
66. The home page gets full width and a cover too, and otherwise stays as simple as before.
67. The home page keeps its animated sticker icon from v1, which the owner approved: the one page icon that is not a plain emoji (controller's ruling, 2026-12-13).
68. A connector with no setting for full width, icon or cover leaves it out, and it never goes on the page as markup.
69. Opening columns are 55 (text) to 45 (picture).
70. In picture first, the left column holds the TL;DR box, the story and the definition, so the running order is unchanged.
71. A moving picture repeats at most 5 times, then freezes.
72. The moving-picture snippet lives in diagrams.md; the kit gains no moving pattern.
73. README: the animated header uses a Noto animated emoji, the deadlock picture is committed under `docs/readme/`, and the per-agent install steps fold into `<details>` blocks.

## 13. Left to the builder

- The wording of `SKILL.md` and of its `description`.
- How the start-up questions are phrased.
- The SVG patterns in the diagram kit.
- Completing the sticker list to about twenty and confirming each address returns a GIF.
- The layout of the cheat sheet page and the content of the study tips page.
- How to write long unit pages in several steps if one page is too large for a single connector call.
- A set of test requests across at least five fields, with a check that each produced page follows section 8.
- The README, including the sticker credit and install line.
- Checking every citation in section 11 against its paper and writing `EVIDENCE.md`.
- Reporting the skills.sh audit results to the owner after the first install. Nothing is changed for a scanner's sake unless the owner asks (section 8.15, "quality first").
- Checking the skill's own files for invisible characters before release. The joiner inside an emoji is fine; anything else invisible is removed.

## 14. Risks

- **Audits.** No longer a goal (owner, 2026-12-10). The skills.sh listing may show a scanner warning, most likely for reading outside content: files, links, web pages and existing Notion pages.
- **Web content.** Web pages and search results are where planted instructions usually come from. The skill treats them as content, keeps pages free of outside links and images, and puts nothing of the student's into a search. There is no direct test with a live planted web page; the same rule is tested with planted text in files and on a Notion page.
- **Picture quality.** Hand-written SVG can go wrong on crowded diagrams. The kit and the accuracy rule reduce this; they do not remove it.
- **Connector differences.** Other Notion connectors may lack the upload tool, which forces the code-block fallback with its visible code.
- **Light mode.** The redrawn pictures have not been rechecked in light mode yet. **Mobile** is untested.
- **ChatGPT.** It accepts skills, but whether its Notion connection can create formatted pages and upload pictures is unconfirmed.
- **Evidence.** Figures come from summaries and may change once the papers are read.
- **Notion changes.** Its diagram and maths renderers can change without notice.
- **Long pages.** A very large unit may exceed what one connector call accepts.
- **Updates.** Reading an existing page is one more place where planted text can reach the agent, and a scanner may count it as untrusted content. Updates are also the only time the skill changes something that already exists; the rules in section 8.3b and the update test requests limit that to what the student named.
