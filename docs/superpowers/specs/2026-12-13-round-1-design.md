# Round 1: livelier pages and a short README

Date: 2026-12-13. Status: approved by the owner in chat ("run the improvement round 1"). This document amends the main design record, `docs/superpowers/specs/2026-12-10-adhd-notes-design.md`. Where the two disagree, this one wins.

## Why

After the v1.0.0 release, the owner read the notes. The explanations work, but the pages "feel boring with everything looking the same", and the structure could show more visually. In the owner's words: "if i got a graph in the starting itself, it would have helped me visualize it." The README is "too plain. no animations, stickers or anything and too long."

The owner also set a limit on how this is done: "you dont have to insert them as general rules because that would make the skill of 1000 lines consuming a lot of tokens. just the general idea and intelligence is what i want."

## What the owner decided

- Pages are full width by default.
- Each page gets an icon and a cover, "just for fun".
- Columns: "explaining the topic on the left while the diagrams go on the right".
- A picture at the start of a topic when it helps the student see the idea.
- Pictures may move. The demo page, where a dot travels round the deadlock cycle four times and stops, was "perfect".
- The rules stay short: a general idea, not long rule lists.
- README: "remove everything thats unnecessary for the user, for example credits, safety, the science etc. just one line is enough for science. it should be as short as possible." It should have life: animations and stickers.

## Goals

1. **Page settings.** Every page the skill creates (home, unit, single topic, cheat sheet, study tips) is full width, with a cover from a fixed list of Notion's own gallery covers. Pages in one set get different covers. Notes pages, the cheat sheet and study tips get a plain emoji icon that fits the page; the home page keeps its animated sticker icon from v1.
2. **Picture first.** When a topic's core idea is a shape (a cycle, a graph, a structure, a process or a comparison), its main picture goes beside the opening explanation, in two columns: text on the left, picture on the right. The topic's other pictures stay under their text. This replaces call 7 of the main record ("Pictures sit on their own line under the text, not in side-by-side columns").
3. **Moving pictures, now and then.** When motion is the idea itself, such as a cycle going round, a queue moving or a message travelling, the SVG picture can carry a simple animation:
   - one moving element;
   - slow;
   - a few rounds, then it stops.
   Most pictures stay still. The demo page's deadlock picture is the reference example.
4. **Variety.** Every page keeps the same running order. The look varies from page to page: cover, icon, the kinds of pictures, and columns where they help.
5. **Short rules.** The new rules are a few lines of principle, mostly in `references/page-style.md` and `references/diagrams.md`. SKILL.md gets only a pointer. It stays at or under 3700 words and 500 lines.
6. **README remake.** The README becomes short and lively, with these parts:
   - a header with an animated sticker;
   - the animated deadlock picture as a taste of the pages;
   - what you get, in emoji bullets;
   - install: one command, the claude.ai zip, and connecting Notion, with per-agent details folded away;
   - two or three example requests;
   - one line for the science, linking `EVIDENCE.md`.

   Credits, safety, the science section and the long works-with table go. This overrides section 8.14 of the main record ("every README statement has a source") for the README only. `EVIDENCE.md` keeps its sources.

## Non-goals

- Lottie files. As far as we checked, Notion cannot play a Lottie file: it needs a player and hosting, and a LottieFiles account would break the one-install promise.
- No new dependency, and no script in the skill folder.
- No change to the running order, the colours, the voice, the coverage rules or the safety rules, apart from the cover addresses (see Constraints).
- Version 2 (other note apps) is out of scope.

## Anti-goals

The round fails, even if it technically works, if any of these happen:
- a picture moves forever, or has more than one moving thing;
- a page looks busy;
- an icon jokes about a serious topic (illness, death, people harmed);
- a cover comes from a random web image.

## Constraints

- Notion's connector takes `full_width`, `icon` and `cover` (an external image address) when it creates a page. All three were confirmed on the demo page, read back on 2026-12-13.
- Columns use `<columns>` and `<column ratio="...">`. The skill already uses them for stickers.
- The gallery covers live at `https://www.notion.so/images/page-cover/<name>.png`. Checked on 2026-12-13, these return 200: `gradients_2`, `gradients_3`, `gradients_4`, `gradients_5`, `gradients_8`, `solid_red`, `solid_yellow`, `solid_blue`, `solid_beige`. These return 404 as `.png`: `gradients_10`, `gradients_11`. Only addresses that return 200 go on the list.
- Safety boundaries: the list of addresses allowed on a page gains "a cover from the cover list". Nothing else is loosened.
- A moving picture uses SVG's own animation elements (`animate`, `animateMotion`, `animateTransform`) with a finite repeat count, at most 5, and `fill="freeze"`. Never `indefinite`, never CSS, never script. It uploads the same way as any picture.
- The skill folder holds only `.md` and `.svg` files.

## Approaches

- **A, chosen: instructions only.** Moving pictures are SVG animations sent through the upload path the skill already uses. Covers come from a fixed list, the way stickers do. The new rules are short principle lines. This keeps the skill one install, with no accounts or tools, and the demo proved it works in Notion.
- **B: Lottie through LottieFiles embeds.** Rejected. The student would need an account and hosting, and Notion does not play a Lottie file as a picture.
- **C: animated GIFs rendered by a script.** Rejected. The skill has no scripts, and rendering needs tools the student does not have.

## Calls made by Claude (the owner should check)

1. The opening columns are about 55 (text) to 45 (picture).
2. An animation repeats at most 5 times, then freezes.
3. Covers are Notion gallery gradients and solid colours only.
4. Notes pages, the cheat sheet and study tips get a plain emoji icon, not an animated sticker. The home page keeps its animated sticker icon from v1, which the owner approved. Stickers otherwise stay as box icons and small extras.
5. The home page gets full width and a cover too, and otherwise stays as simple as before.
6. README: the animated header uses a Noto animated emoji. The deadlock picture is committed under `docs/readme/`, and the per-agent install steps fold into `<details>` blocks.

## Testing

- The unit tests and the page linter are updated wherever the new rules touch them.
- There is one behaviour round of three requests, each run once, with no rerun rounds:
  - E1: deadlock, one topic;
  - E2: kinematics, a set with formulas;
  - E18: big data basics, with units the skill makes itself.

  The contract judge checks them, and the owner looks at the pages.

## Left to the builder

- The exact wording of the principle lines.
- Where in page-style.md the picture-first pattern sits.
- Whether the kit gains a moving example SVG or only a snippet in diagrams.md.
- Which linter rules need changing.
