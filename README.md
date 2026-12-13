<h1 align="center">
  <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f9e0/512.gif" width="64" alt="🧠"><br>
  adhd-notes
</h1>

<p align="center"><b>Exam notes that don't feel like a wall of text, written straight into your Notion.</b></p>

<p align="center">
  <img src="docs/readme/deadlock.svg" width="560" alt="A dot goes round the deadlock cycle: P1 waits for R2, held by P2, which waits for R1, held by P1."><br>
  <sub>A moving picture from a deadlock page. The dot goes round a few times, then stops.</sub>
</p>

## What you get

- 📚 **Every concept covered**, one page per unit, in short chunks, with a clickable index at the top.
- 🖼️ **Pictures it draws itself.** When the idea is a shape, its picture sits right beside the explanation. Now and then one moves, like the one above.
- 🧮 **Formulas that render**, 💡 memory tricks, and quiz and flashcard toggles to test yourself as you go.
- 🎨 **Pages that don't all look the same:** full width, each with its own icon and cover.
- 📋 **A last-night cheat sheet** with every formula, key term and rule in one place.
- 🔁 **Notes that grow.** Later, ask it to add a topic or fix one part, and it updates the same notes.
- <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f389/512.gif" width="20" alt="🎉"> **A little sticker** every time you finish a topic.

## Install

```sh
npx skills add PrathamTaneja0/adhd-notes
```

It finds the agents you have, like Claude Code, Codex or Cursor. You need Node.js 22.20 or later.

**On claude.ai?** Grab `adhd-notes.zip` from the [latest release](https://github.com/PrathamTaneja0/adhd-notes/releases/latest) and upload it (steps below).

**Then connect Notion**, since that's where your notes go: open your assistant's connectors, find Notion and sign in.

<details>
<summary>Uploading to claude.ai, step by step</summary>

1. Turn on code execution: Settings > Capabilities > "Code execution and file creation" (or "Create and edit files"). On Team and Enterprise, an owner turns on "Cloud code execution and file creation" and "Skills" in Organization settings > Plugins & skills.
2. Click "Plugins" in the sidebar, then "Add" > "Upload plugin", and pick the zip. If your sidebar shows "Customize" instead: Customize > Skills > "+" > "+ Create skill" > "Upload a skill", then switch it on there.

</details>

<details>
<summary>Picking an agent, or installing for all your projects</summary>

- Add `-a` and the agent's name to choose it yourself, like `-a claude-code`.
- Add `-g` to use the skill in all your projects, not just this one.
- Claude Code 2.1.273 or later also loads a skill you uploaded on claude.ai, when you sign in with the same Claude account (not with an API key).

</details>

<details>
<summary>Connecting Notion, step by step</summary>

- **In your assistant:** search for Notion in its connector or plugin library and follow the prompts. Or, in Notion: Settings > Notion MCP, then pick your assistant.
- **Claude Code:** run `claude mcp add --transport http notion https://mcp.notion.com/mcp`, then type `/mcp` and sign in.
- **Codex:** add this to `~/.codex/config.toml`, then run `codex mcp login notion`.

  ```toml
  [mcp_servers.notion]
  url = "https://mcp.notion.com/mcp"
  ```

- **Pictures need file upload.** Ask your assistant "list your Notion tools". If none uploads a file, diagrams come out as code blocks (switch a block to Preview to see it drawn). Notion's own connector at `https://mcp.notion.com/mcp` can upload. In ChatGPT, the built-in Notion connector may not, so add that one as a custom connector instead.
- You need to be a member of the Notion workspace, not a guest.

</details>

## Use it

Just ask, in your own words:

- *"Make ADHD notes in Notion for my Operating Systems exam, units 1 to 3. Slides attached."*
- *"Turn my biology slides into exam notes in Notion. Exam in 5 days."*
- *"Add a topic on page replacement to my OS notes."*

It asks up to three quick things first (voice, study material, exam date), and you can skip any of them.

🔬 **The science, honestly:** only self-quizzing was tested as a way of studying with students who have ADHD. Every rule is graded, with its sources, in [the evidence file](EVIDENCE.md).

Not medical advice. Stickers: [Noto Emoji](https://github.com/googlefonts/noto-emoji), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
