# Diagrams

How to draw the pictures on a notes page: when to draw one, the look, the kit of ready patterns, and how a picture gets onto the page. Every diagram is an SVG picture you write, upload and place as an image.

## When to draw

- **One mind map per unit page**, under the heading "🗺️ The whole unit on one screen": the whole unit as a tree, with the topics as its leaves.
- **Inside a topic**, a picture wherever it explains a process, structure, comparison, timeline, cycle or graph (part 5 of the running order in page-style.md).
- **Picture first.** When the topic's core idea is a shape, its main picture sits beside the opening, not under it, if it is about as tall as wide; a wide flat one goes under the opening text (see "Picture first" in page-style.md).
- **Never a picture that only decorates.** When a picture would add nothing the text and tables do not already say, leave it out.

## The look

Every kit pattern already has this look. Keep it when you fill one in.

- Transparent background: nothing is drawn behind the shapes.
- Every shape has a fill from the table below and a 2-unit outline in the outline colour beside it, a darker shade of the same colour, so it shows on a white page and on a dark one. Mid-tone fills are the rule; the light fills are for leaves and comparison rows, and no fill is paler than them.
- Dark text inside shapes, at size 13.5 or larger.
- Grey for connecting lines, arrows, axes and loose labels. Arrowheads are small triangles.
- One colour per branch, stage or actor.
- 640 units wide, font family `Segoe UI, Arial, sans-serif`.

| Role | Fill | Outline |
| --- | --- | --- |
| Red | `#e57373` | `#c62828` |
| Blue | `#64b5f6` | `#1565c0` |
| Green | `#81c784` | `#2e7d32` |
| Yellow | `#ffd54f` | `#f9a825` |
| Purple | `#ba68c8` | `#7b1fa2` |
| Orange | `#ffb74d` | `#ef6c00` |
| Light red, blue, green (leaves) | `#ef9a9a`, `#90caf9`, `#a5d6a7` | `#e57373`, `#64b5f6`, `#81c784` |
| Text inside shapes | `#1a1a1a` | |
| Lines and loose labels | `#757575` | |
| Loose accent labels | `#e53935`, `#1e88e5`, `#43a047` | |

An accent label takes the accent of its actor's colour: red, blue or green. The plotted line on a graph is accent blue.

## The kit

The patterns are in `assets/diagram-kit/`. Each is a finished picture with placeholder labels in capitals. This table is the overview; the comments inside each pattern carry the detail: what repeats, what to recompute and where labels go.

| Pattern | Use it for | To add or remove an element | Recompute when the count changes |
| --- | --- | --- | --- |
| [steps.svg](../assets/diagram-kit/steps.svg) | a process in order, left to right | copy or delete a box with its label, its note and one arrow | box width, every box's x, the arrows (five steps at most) |
| [cycle.svg](../assets/diagram-kit/cycle.svg) | stages that repeat | copy or delete a stage box and one arrowhead | every stage's centre on the circle, every arrowhead's turn (five stages at most) |
| [tree.svg](../assets/diagram-kit/tree.svg) | the unit's mind map, or any hierarchy | copy or delete a leaf or a branch, with its connectors | leaf positions, then branch and root centres, the connectors, the height |
| [stack.svg](../assets/diagram-kit/stack.svg) | layers, such as network layers or memory levels | copy or delete a layer with its side label | layer positions, the height |
| [timeline.svg](../assets/diagram-kit/timeline.svg) | runs or events over time, such as a scheduling time chart | copy or delete a bar, and add or delete its ticks | the scale from the end time, every bar's x and width, the ticks |
| [comparison.svg](../assets/diagram-kit/comparison.svg) | two things side by side, point by point | copy or delete a row on both sides at once | row positions, the height |
| [grid.svg](../assets/diagram-kit/grid.svg) | two yes-or-no questions crossed, such as a confusion matrix | nothing: it is always two by two | nothing |
| [graph.svg](../assets/diagram-kit/graph.svg) | how one quantity changes with another | copy or delete a point in the line, its circle and its label | the scales from the largest values, the ticks, every point |

## Filling in a pattern

1. Pick the pattern that matches what the picture explains, and read it with its comments.
2. Replace every placeholder in capitals. Labels follow the language of the notes.
3. **Accuracy rule.** Every label comes from the page text: every label and number in the picture also appears in the page text or a table. A picture built from numbers, such as a time chart or a graph, is derived from the worked example on the page and checked against it, bar by bar and point by point.
4. After adding or removing an element, recompute what its comments name, and check that no label runs past its box and no two shapes overlap. A label that does not fit gets a wider box or a second line, never a font under 13.5.
5. Remove every comment. The picture you upload holds shapes, lines and text only, plus the `animate`, `animateMotion` or `animateTransform` of a moving picture: no script, link, style block, embedded image or outside reference, and no address except the SVG namespace on its first line.

## Moving pictures

Most pictures stay still. When motion is the idea itself, such as a cycle going round, a queue moving or a message travelling, the picture should move, so give it that one dot rather than leaving it still: one slow moving element, at most 5 rounds, then it stops, and the picture still reads right once it has. Use only SVG's own `animate`, `animateMotion` or `animateTransform`, never CSS or script, and never a repeat that does not end. Never two moving pictures in one topic.

The approved example is a dot travelling round a cycle. Draw it before the shapes it passes behind, and set `path` to the route it follows, such as the circle through a cycle's stages.

```text
<circle r="8" fill="#ffb74d" stroke="#ef6c00" stroke-width="2"><animateMotion dur="8s" repeatCount="4" fill="freeze" path="..."/></circle>
```

## Putting a picture on the page

1. Upload the picture with the connector's tool for uploading an attachment: the SVG text as the content (UTF-8, at most 200 KiB) and a file name ending in `.svg`. The tool returns a source reference for the file.
2. Place it in the same step: put that reference in an image line, in the call that creates the page or in an insert into the page. An upload that is not placed within one hour is deleted.

```text
<image source="IMAGE_SOURCE">Who runs when, time slice 2</image>
```

3. The image line stands alone under the text it explains, with a blank line above and below, and its caption in the language of the notes (see "Picture with a caption" in page-style.md). For picture first, it goes in the right column instead (see "Picture beside the opening" in page-style.md).
4. Read back, the picture has a new source. Keep it exactly as read in any later update.

## Without an upload tool

When the connector has no tool for uploading an attachment, draw the diagram as a mermaid flowchart in a code block. Put one plain line above it telling the student they can switch the block to Preview to see it drawn. Draw a mind map as a left-to-right flowchart tree, never as the mermaid mindmap type. The accuracy rule and the language rule hold here too. There are no opening columns and nothing moves: every code block sits under the text it explains.

````text
Switch the block below to Preview to see the diagram.

```mermaid
flowchart LR
  U[CPU scheduling] --> N[Non-preemptive]
  U --> P[Preemptive]
  N --> N1[FCFS]
  N --> N2[SJF]
  P --> P1[Round Robin]
```
````
