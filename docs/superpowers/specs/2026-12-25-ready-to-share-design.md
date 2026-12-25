# Ready to share: an easier start, and what to do when Notion is full

Date: 2026-12-25. Status: approved by the owner in chat ("go ahead with 1"). This document amends the main design record, `docs/superpowers/specs/2026-12-10-adhd-notes-design.md`. Where the two disagree, this one wins.

## Why

The owner wants the skill to reach more students, "even free ones". Four things get in their way today:

- **Notion fills up.** Since 23 November 2026, a new free Notion workspace with one member holds 5,000 blocks for life, and deleting gives nothing back. A unit of notes from our test runs takes about 300, plus the home page, the cheat sheet and study tips, so the space runs out after roughly 10 to 15 units. The skill says nothing about it.
- **The first step is a terminal command.** Most students have never opened one.
- **Nobody sees a finished page** before installing. The README shows one diagram.
- **Three tests fail on main** since pull request 2, and nothing runs them automatically.

## What the owner decided

- Go ahead with this round.
- No try-out on a fresh free account for now. So where the README describes a screen on claude.ai, it follows Anthropic's own help pages, and we say it is not tested there.

## Goals

1. **A rule for a full Notion.** When Notion refuses new content because the workspace is full, the student still gets the whole of their notes. What is saved stays saved, the rest is written in the chat, and the reply says which is which.
2. **A finished page in the README**, near the top, with the parts that make the notes different: the short summary box, the story, the picture beside it, the exam alert, the quiz and the sticker.
3. **An easier start.** The claude.ai steps come first and need no terminal. The student pastes one address, `PrathamTaneja0/adhd-notes`, and the Notion connection comes with it. The zip and the terminal command stay for those who want them.
4. **True statements in the README.** The ChatGPT tip is wrong for free accounts and goes. The README says what Notion's free limit is, that students can get Notion's student plan free, that Claude is 18+, and that the notes come in the student's own language.
5. **All tests pass**, and a small GitHub job runs them on every change.

## Non-goals

- Other note apps, and any change to the look, the running order, the voice, the coverage rules or the safety rules.
- Fewer blocks per page. Coverage wins over brevity, and a thinner page to save space breaks that promise.
- Extra plugin fields that only a store listing needs (icon, support link, privacy link). They wait until there is a listing to fill in.

## Constraints

- SKILL.md stays at or under 3,700 words and 500 lines. It is at 3,724 now, so the new rule needs room. The room comes from the list "What to read, by situation", which repeats "Reference files".
- The README stays at or under 80 lines.
- The skill folder holds only `.md` and `.svg` files, and SKILL.md names no connector tool by its exact name.
- Notion documents the limit for its API and says its connector "has a separate enforcement policy", with no details. So the rule goes by what the refusal says, not by a number or an error code.
- `npx skills add PrathamTaneja0/adhd-notes` must keep finding exactly one skill.

## Approaches

- **A full Notion.**
  - A, chosen: finish in the chat. The student loses nothing and can paste it in later.
  - B: count blocks first and warn. Rejected: the skill cannot see how full a workspace is, so it would guess and worry students for nothing.
  - C: write shorter pages. Rejected, see Non-goals.
- **One address to paste.**
  - A, chosen: the repository is its own plugin. Three small files at the root point at the skill that is already there.
  - B: a second repository for the plugin. Rejected: two copies to keep in step.
- **The picture of a page.**
  - A: a photo of the page in Notion. Best, but it needs a signed-in Notion window, which this round did not have.
  - B, chosen for now: the same page redrawn from its real text by a throwaway script, and labelled as redrawn. The owner can swap in a photo later.

## Calls made by Claude (the owner should check)

1. The plugin's author is shown as `PrathamTaneja0`, the GitHub handle.
2. The plugin has no version number, so an update reaches people without us remembering to raise it.
3. "ADHD Notes" is the name shown in the plugin list.
4. The README keeps the moving deadlock picture, smaller in importance than the finished page.

## Testing

- Unit tests: the new rule's key phrases stay in SKILL.md, the plugin files are valid and hold no personal details, and the three failing tests pass.
- Behaviour: fresh agents get a stand-in Notion connector that refuses new blocks part-way, first without the rule and then with it. Nothing is written to a real workspace.
- `claude plugin validate`, and a real install into an empty settings folder.
- Fresh readers check the README against the official pages, and follow it as a new student would.
