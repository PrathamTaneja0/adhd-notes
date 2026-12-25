<h1 align="center">
  <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f9e0/512.gif" width="64" alt="🧠"><br>
  adhd-notes
</h1>

<p align="center"><b>Exam notes that don't feel like a wall of text, written straight into your Notion.</b><br>A free add-on for Claude. <a href="#start">Start here</a>, no terminal needed.</p>

![A Notion page about deadlock. On the left, a short summary box, a story about two flatmates with one pan and one spatula, and the exam-ready definition. On the right, a drawing of the loop. Further down, a memory line, an exam alert, three quiz questions that open to show the answer, and a thumbs-up sticker.](docs/readme/page.png)

<p align="center"><sub>Part of a page it wrote about deadlock, redrawn here from the real text.</sub></p>

## What you get

- 📚 **Every concept covered**, one page per unit, in short chunks, with a clickable index at the top.
- 🧮 **Formulas that render**, 💡 memory tricks, and quiz toggles to test yourself as you go, plus flashcards in subjects full of terms.
- 📋 **A last-night cheat sheet** with every formula, key term and rule in one place.
- 🗣️ **Your language**, mixes like Hinglish included, as clean or as sweary as you like.
- 🔁 **Notes that grow.** Later, ask it to add a topic or fix one part, and it updates the same notes.
- 🖼️ **Pictures it draws itself.** Now and then one moves:

<p align="center"><img src="docs/readme/deadlock.svg" width="400" alt="A dot goes round the deadlock cycle: P1 waits for R2, held by P2, which waits for R1, held by P1."></p>

## Start

**On claude.ai in your browser, or in the Claude desktop app** (for people aged 18 and over):

1. **Check one switch:** in [Settings > Capabilities](https://claude.ai/settings/capabilities), "Code execution and file creation" (or "Create and edit files") should be on. It usually is.
2. **Add the skill:** open the [Plugins page](https://claude.ai/customize/plugins), choose **Add > Add marketplace** (then **Add from a repository**, if Claude asks), and paste `PrathamTaneja0/adhd-notes`. Then pick **ADHD Notes** and select **Add**.
3. **Connect Notion:** sign in when Claude asks. If it doesn't ask, open the plugin and connect Notion under **Connectors**.
4. **Ask:** start a new chat, on your phone too if you like, and [say what you need](#use-it).

**In Claude Code:** type `/plugin install adhd-notes --marketplace PrathamTaneja0/adhd-notes`, then `/mcp` to sign in to Notion.

**In Codex, Cursor and other agents:** run this (it needs Node.js 22.20 or later), then connect Notion.

```sh
npx skills add PrathamTaneja0/adhd-notes
```

Stuck? [Tell me where](https://github.com/PrathamTaneja0/adhd-notes/issues).

<details>
<summary>No "Add marketplace" in your menu?</summary>

Get `adhd-notes.zip` from the [latest release](https://github.com/PrathamTaneja0/adhd-notes/releases/latest) and choose **Add > Upload skill** (or **Upload plugin**), and turn the skill on if it's off. Then find Notion on the [connectors page](https://claude.ai/customize/connectors) and connect it. On a Team or Enterprise plan, an owner may have to allow this first.

</details>

<details>
<summary>Connecting Notion in other agents</summary>

- **Codex:** run `codex mcp add notion --url https://mcp.notion.com/mcp`, then `codex mcp login notion`.
- **Others:** look for Notion among the connectors, or add `https://mcp.notion.com/mcp`, Notion's own. With one that can't upload files, pictures come out as code blocks.
- You need to be a member of the Notion workspace, not a guest.

</details>

**Notion's free plan can fill up.** A free workspace made since 23 November 2026, with just you in it, holds 5,000 blocks for good: roughly 10 to 15 units of notes, and deleting pages frees none. **Notion's student plan is free**, with no block limit, if the workspace is only yours and you sign in with a university email Notion recognises. In Notion, on a computer: Settings > Upgrade plan > Get free education plan. If you do run out, you get the rest of your notes in the chat.

## Use it

Just ask, in your own words:

- *"Make ADHD notes in Notion for my Operating Systems exam, units 1 to 3. Slides attached."*
- *"Turn my biology slides into exam notes in Notion. Exam in 5 days."*
- *"Add a topic on page replacement to my OS notes."*

It asks up to three quick things first (voice, study material, exam date), and you can skip any of them. Your notes go to your own Notion, as private pages. The stickers on them load from Google.

🔬 **The science, honestly:** of the rules behind these notes, only self-quizzing was tested as a way of studying with students who have ADHD. Every rule is graded, with its sources, in [the evidence file](EVIDENCE.md).

Not medical advice. Stickers: [Animated Noto Emoji](https://googlefonts.github.io/noto-emoji-animation/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
