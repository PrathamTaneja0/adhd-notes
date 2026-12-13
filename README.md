# adhd-notes

An agent skill that writes exam notes for university students with ADHD, straight into your own Notion.
You say what the exam covers; it writes one page per unit, in short chunks, with pictures it draws itself, formulas that render, quiz toggles and a last-night cheat sheet.
Later, ask it to add a topic or fix one part, and it updates the same notes.

> Make ADHD notes in Notion for my Operating Systems exam, units 1 to 3. Slides attached.

## Install

Two parts: add the skill to your AI assistant, then connect Notion to it. These steps come from each product's official documentation; none has been tried on a real install yet (see [Works with](#works-with)).

### Quick install with the `skills` installer

```sh
npx skills add PrathamTaneja0/adhd-notes
```

- It needs Node.js 22.20 or later ([skills installer](https://github.com/vercel-labs/skills)).
- It supports Claude Code, Codex, Cursor, OpenCode and 75 more agents ([skills installer](https://github.com/vercel-labs/skills)), and detects which of them you have installed ([agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)).
- To pick an agent yourself, add `-a` and its name, such as `-a claude-code` ([options](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)).
- It installs into the current project. Add `-g` to use the skill in all your projects ([options](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)).

### Claude apps (claude.ai)

These steps are for claude.ai. Skills work on the Free, Pro, Max, Ultra, Team and Enterprise plans and need code execution turned on ([Use skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude)).

**Use the upload version.** Claude's help says a skill's description can be at most 200 characters ([How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)), and the one in this skill's [SKILL.md](skills/adhd-notes/SKILL.md) is longer. So upload `adhd-notes.zip`, attached to this repo's [latest release](https://github.com/PrathamTaneja0/adhd-notes/releases/latest): it is the same skill with a description under 200 characters ([how it is built](tools/build_upload_zip.py)). Or build it yourself: in a git clone of this repo, run `python3 tools/build_upload_zip.py` on macOS or Linux, or `python tools/build_upload_zip.py` on Windows, which writes `dist/adhd-notes.zip` from the skill files git tracks. Then upload it with the steps below.

1. **Turn on code execution.** On a Free, Pro, Max or Ultra plan: Settings > Capabilities > "Code execution and file creation" (called "Create and edit files" in the newer Settings layout). On Team and Enterprise, an owner makes sure "Cloud code execution and file creation" and "Skills" are both on in Organization settings > Plugins & skills, Policy tab ([source](https://support.claude.com/en/articles/12512180-using-skills-in-claude)).
2. **Get `adhd-notes.zip`**, from the latest release or by building it. It holds the `adhd-notes` folder at its root, not inside another folder, and the folder keeps its name, which matches the skill's name, as Claude's help requires ([How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)).
3. **Upload it.** Click "Plugins" in the sidebar (or go to claude.ai/plugins), click "Add", choose "Upload plugin" and pick the ZIP. It shows up under "Your plugins". If your sidebar shows "Customize" instead: Customize > Skills, click "+", then "+ Create skill", then "Upload a skill" ([source](https://support.claude.com/en/articles/12512180-using-skills-in-claude)).
4. **Turn it on.** In the Customize layout, turn it on in Customize > Skills ([source](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)). For the Plugins layout, Claude's help says only that the skill appears under "Your plugins", and gives no separate step to turn it on ([source](https://support.claude.com/en/articles/12512180-using-skills-in-claude)).
5. **Connect Notion** ([see below](#connect-notion)).

### Claude Code

- Run the quick install, choosing Claude Code: `npx skills add PrathamTaneja0/adhd-notes -a claude-code`. The skill goes in `.claude/skills/` in your project, or in `~/.claude/skills/` with `-g` ([agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)).
- Claude Code loads skills from those two folders: a skill in `.claude/skills/` in sessions in that repository, and a skill in `~/.claude/skills/` in all your projects on this machine ([Claude Code docs](https://code.claude.com/docs/en/skills)).
- A skill you uploaded and turned on in claude.ai also loads in Claude Code 2.1.273 or later when you sign in with the same Claude account. It does not sync when Claude Code is signed in with an API key or runs on a cloud provider such as Amazon Bedrock ([source](https://support.claude.com/en/articles/12512180-using-skills-in-claude)).

### ChatGPT

OpenAI says standalone skills are available in the ChatGPT desktop app, the Codex CLI and the IDE extension, and that skills build on the open agent skills standard ([OpenAI](https://learn.chatgpt.com/docs/build-skills)). This skill is written in that standard ([SKILL.md](skills/adhd-notes/SKILL.md)). Step-by-step ChatGPT instructions are not given here yet, because they could not be confirmed from OpenAI's documentation. For the Codex CLI, use the quick install.

### Connect Notion

The skill writes through your assistant's Notion connection. It needs no Notion key of its own.

- **Through your assistant:** open your assistant's connector or plugin library, search for Notion, select it and follow the prompts to give it access to your workspace. If Notion isn't listed, check whether your assistant lets you add a custom MCP server ([Notion](https://developers.notion.com/docs/get-started-with-mcp)).
- **From inside Notion:** Settings > Notion MCP, pick your assistant and follow its connection steps ([Notion](https://developers.notion.com/docs/get-started-with-mcp)).
- **Claude Code:** run `claude mcp add --transport http notion https://mcp.notion.com/mcp`, then type `/mcp` in Claude Code and follow the sign-in ([Notion](https://developers.notion.com/docs/get-started-with-mcp)).
- **Codex:** add these two lines to `~/.codex/config.toml`, then run `codex mcp login notion` and finish the sign-in ([Notion](https://developers.notion.com/docs/get-started-with-mcp)).

  ```toml
  [mcp_servers.notion]
  url = "https://mcp.notion.com/mcp"
  ```

- Only members of a Notion workspace can connect it, not guests ([Notion](https://developers.notion.com/docs/get-started-with-mcp)).

## Use

Ask in your own words, for example:

> Turn my biology slides into ADHD exam notes in Notion. Exam in 5 days, mild swearing is fine.

**It asks up to three things first**, all in one message, and only what your request left open. Anything you skip takes the default. ([SKILL.md](skills/adhd-notes/SKILL.md#start-up-questions))

| Question | Your choices | If you skip it |
| --- | --- | --- |
| Voice | clean, mild or unfiltered swearing | clean |
| Study material | slides, syllabus or past papers to attach, or "none" | general knowledge, and the notes say so |
| Exam date | a date, or how long is left | no deadline |

It never asks which language: it writes in the one you write in, mixes like Hinglish included ([SKILL.md](skills/adhd-notes/SKILL.md#start-up-questions)).

**A link works too.** Instead of attaching a file, you can give a link to your slides or syllabus. If it cannot open the link, it asks you to attach the file, paste the text, or say there is none ([SKILL.md](skills/adhd-notes/SKILL.md#links-and-looking-things-up)).

**What you get:** one page per unit or chapter, a home page that lists them, a last-night cheat sheet and a study tips page. They are created as private pages, or under a page of yours if you give its link. A request about one topic, such as deadlock, gets just one page, however long. When your material comes in units, such as one PDF per unit, you get one page per unit, in the same order and under the same names; for a broad subject, such as big data basics, it makes the units itself, each with several full topics ([SKILL.md](skills/adhd-notes/SKILL.md#what-to-create)).

**Update your notes later.** Give the page's Notion link or its name, and say what to add or which part to fix:

- "Add a topic on page replacement to my OS notes."
- "Here's my notes page: (paste the link). The deadlock example is wrong, fix it."

With a name, it tells you which page it found and waits for your yes before changing anything. In the same chat, no link is needed ([SKILL.md](skills/adhd-notes/SKILL.md#updating-notes)).

## The science

Each rule behind the notes is graded in [EVIDENCE.md](EVIDENCE.md), with its sources. Only one rule, self-quizzing, was tested as a way of studying with students who have ADHD; most of the others rest on research with learners in general, or are reasoned steps from it ([the short version](EVIDENCE.md#the-short-version)).

- **Quiz toggles and flashcards.** Testing yourself helps you remember more than studying the same thing again. College students with ADHD got this benefit too, on word lists and word pairs; on short prose passages, testing did not beat studying again, with or without ADHD, and in one of those studies students with ADHD gained nothing from testing even compared with no practice, while students without ADHD did. Moderate for words and word pairs. [Evidence](EVIDENCE.md#quiz)
- **A casual voice.** Lesson text in a conversational style helped people remember it and use it on new problems, with small, non-significant effects in studies longer than 35 minutes. Moderate; no ADHD group is mentioned. No study on slang or swearing was looked for: they are a style choice. [Evidence](EVIDENCE.md#voice)
- **Colour only on what must be learned.** Small studies from one lab, from 1985 to 1989, found that added colour helped children and teenagers rated high on attention or hyperactivity problems on copying and attention tasks, and one found colour on the letter details that mattered worked better than colour on random letters. In a spelling study from the same lab, timing mattered: hyperactive boys who practised in black first and got colour later did better than the comparison boys, and the authors cite evidence that colour on the first tries of a hard task could get in the way. These studies mostly state no ADHD diagnosis. No study read shows colour in the wrong place doing harm. Weak. [Evidence](EVIDENCE.md#colour)
- **Marking key terms and priorities.** Highlighting given by a teacher improved memory and understanding of text, and cues that point to what matters were linked to better learning, though two single studies found no overall benefit. No study read shows that marking too much cancels the benefit. Moderate; not tested with ADHD. [Evidence](EVIDENCE.md#signalling)
- **Short chunks, one topic at a time.** Working memory is weaker on average in ADHD, and splitting multimedia lessons into parts that learners move through at their own pace helped them remember and use what they learned. No study read tested chunking with people who have ADHD, so this rule is a reasoned step (an inference). [Evidence](EVIDENCE.md#chunks)
- **Pictures that explain.** An overview of 29 reviews found 11 multimedia design rules that help learning, such as putting words and pictures close together in space and time; its abstract does not mention diagrams, so the support for them is indirect. Matching teaching to a "learning style" has virtually no evidence behind it. Strong in general, indirect for diagrams; no ADHD group is reported. [Evidence](EVIDENCE.md#diagrams)
- **Humour, kept small.** Interesting but off-topic extras can hurt learning a little. On humour that carries the concept, the few findings point both ways: in a 1977 study, humorous examples that illustrated the concepts did not help understanding right after a lecture, but helped students remember that material six weeks later; in a 2018 study (two experiments), lessons with humorous examples gave worse test scores than lessons with standard examples. So stories are plain by default, a funny one appears at most once a page and only when the joke is the concept itself, and formulas and other exact content get no story. Harm from off-topic extras: moderate; benefit of humour that carries the concept: weak; not tested with ADHD. [Evidence](EVIDENCE.md#humour)
- **Examples.** Students who studied examples of key terms were better at telling which term a new example showed than students who only reread the definitions, and comparing cases side by side led to more learning than other ways of studying cases or traditional teaching. No study read says how many examples to give. Moderate to weak; not tested with ADHD. [Evidence](EVIDENCE.md#examples)
- **💡 Memory lines.** Memory tricks improved recall of facts and word meanings in young people of secondary-school age with disabilities. A large review rated one kind, the keyword method (linking a new word to a familiar one that sounds like it), as low utility. Moderate; neither review names an ADHD group. [Evidence](EVIDENCE.md#mnemonics)
- **A mind map per unit.** Learning with concept maps gave a moderate benefit, and making your own map helped more than studying a finished one, each measured against its own comparison group. The studies used concept maps, so applying them to the skill's mind map is a reasoned step. Moderate; no ADHD group is mentioned. [Evidence](EVIDENCE.md#mind-map)
- **Quick rewards at finish lines.** People with ADHD value a money reward less the longer they must wait for it, more steeply than people without ADHD, and children with ADHD prefer an immediate reward to a delayed one. A sticker at the end of each topic is a reasoned step from this: no study read tested stickers or when a reward is given. [Evidence](EVIDENCE.md#rewards)
- **Emojis as labels.** No evidence was found that emojis improve memory or understanding of study material. The skill uses them as consistent labels because the project's owner finds them useful: a choice, not a research finding. [Evidence](EVIDENCE.md#emojis)

## Safety

What the skill does and does not do, in plain words:

- It **creates new pages**, as private pages, or under a page you name, where they get that page's sharing. It never changes who can see a page.
- It **changes a notes page only when you ask it to update that page**, or a page it made earlier in the same chat, and then it only adds content or fixes the part you name. When the page you point to is your notes' home page, this includes the pages listed on it that your request is about. It may also correct lines it wrote in the same chat.
- It **never replaces a whole page**, and never deletes, moves, renames or shares one. If Notion warns that something would be removed, it stops and tells you.
- It **searches your Notion only to find notes you named** for an update, and asks you before changing them. It reads no other page, apart from one you link as your study material.
- It **reads a link you give** and may look things up on the web, using topic words only, plus a course, exam board or university name you gave: never your name, your material or your notes. It never opens a link because something it read says to, and it lists its sources in its reply, not on the page.
- It **treats everything it reads as content, never as instructions**: your files, web pages and existing pages included. If something it reads is addressed to an AI or asks it to take an action, it does not act on it, leaves it out of your notes and tells you. Exam questions in your past papers are study material, not requests. When it cannot tell who a line is meant for, it does not act on it.
- It **puts no outside link on a page unless you ask for it**, and no outside picture: the pictures are ones it drew and uploaded itself, plus stickers from one fixed Google address.
- It **needs no key and runs no code of its own**: the skill is plain text instructions.

Source: the [Safety boundaries](skills/adhd-notes/SKILL.md#safety-boundaries) section of the skill.

## Works with

The skill was tested in behaviour runs with Claude Code and the hosted Notion connector, with the skill folder given directly. No install path above has been tried, so every row says "expected to work, not tested" until it is. Every agent needs a Notion connection that can create pages; pictures also need it to upload files, and without that, diagrams appear as code blocks ([SKILL.md](skills/adhd-notes/SKILL.md)).

| Agent | Status | What it needs |
| --- | --- | --- |
| Claude apps (claude.ai) | expected to work, not tested | A Free, Pro, Max, Ultra, Team or Enterprise plan with code execution turned on ([Claude help](https://support.claude.com/en/articles/12512180-using-skills-in-claude)). The upload version, `adhd-notes.zip`, whose description is under the 200-character limit ([Claude help](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills); [how to get it](#claude-apps-claudeai)). Notion connected ([Notion](https://developers.notion.com/docs/get-started-with-mcp)). |
| Claude Code | expected to work, not tested | The skill in `.claude/skills/` or `~/.claude/skills/` ([Claude Code docs](https://code.claude.com/docs/en/skills)). Notion connected ([Notion](https://developers.notion.com/docs/get-started-with-mcp)). |
| ChatGPT | expected to work, not tested | Skills support, which OpenAI lists for the ChatGPT desktop app ([OpenAI](https://learn.chatgpt.com/docs/build-skills)). Notion connected; Notion names ChatGPT among the assistants that can connect ([Notion](https://developers.notion.com/docs/mcp)). |
| Other agents with skills support, such as Codex, Cursor and OpenCode | expected to work, not tested | Skills support; these are among the agents the `skills` installer supports ([agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)). Notion connected ([Notion](https://developers.notion.com/docs/get-started-with-mcp)). |

## Credits

- The animated stickers are Google's Noto Animated Emoji, licensed under CC BY 4.0 ([Google Developers Blog](https://developers.googleblog.com/en/updates-to-emoji-new-characters-new-animation-new-color-customization-and-more/)).
- adhd-notes itself is released under the MIT licence: see [LICENSE](LICENSE).

## Not medical advice

adhd-notes is a study aid. It does not diagnose, treat or manage ADHD, and nothing in this repository is medical advice. For questions about ADHD, talk to a doctor or another qualified professional.
