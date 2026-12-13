# Extras

Everything beyond the topics themselves: the last-night cheat sheet, the study tips page, the flashcards section, the recap of a single-topic page, and how to work through a request too big for one run. Every page here keeps the look and markup of page-style.md.

## Contents

- Last-night cheat sheet
- Study tips page
- 🃏 Flashcards
- 📌 Recap
- Big requests: batches

## Last-night cheat sheet

The whole set of notes compressed onto one page, for the night before the exam.

Build it by going down each notes page from top to bottom, details and tables included.

- Open with the index, as a unit page does, so every unit is one click away.
- One section per unit, in study order, under a level-2 heading with the unit's emoji and name. A divider between units.
- **One line per concept**, as a list item: the key term bold and yellow, what it is in a few words, and what it leads to in green.
- **Every formula** in the notes, each on its own line in inline maths. A formula too long for one line goes in a display block under its line.
- **Every mnemonic**: each 💡 line from the notes, in pink, as it is written there.
- The same colours with the same meanings as the notes. No stories, examples, cases, boxes, quiz toggles or pictures, not even a short example inside a concept line.

```text
<toggle heading="h2">
📑 Index

<table-of-contents />
</toggle>

<h2 color="blue">
⏱️ Unit 3: CPU scheduling
</h2>

- <b><span color="yellow">FCFS</span></b>: processes run in the order they arrive, each until it finishes → <span color="green">one long process makes everyone behind it wait</span>
- <b><span color="yellow">Round Robin</span></b>: each process gets the CPU for a fixed <b><span color="yellow">time quantum</span></b> in turn; if it is not finished, it goes to the back of the ready queue → <span color="green">preemptive and starvation-free</span>
- Turnaround time: $\text{Turnaround} = \text{Completion} - \text{Arrival}$
- Waiting time: $\text{Waiting} = \text{Turnaround} - \text{Burst}$

💡 <span color="pink">Big slice = boring queue. Tiny slice = all switching, no work.</span>

---
```

## Study tips page

A short page of tips for before, during and after studying. Self-quizzing comes first, because it has the best support.

- Write these tips, in this order, and no others: each one was picked because learning research supports it. Put them in the voice and language of the notes, and keep what each one says.
- Leave out a tip about a part the notes do not have, such as flashcards.
- No checklist, tick box, plan, timetable or timer, and never call a tip proven for ADHD.

```text
Short version: quiz yourself more than you reread 👇

<h2 color="blue">
🎒 Before you start
</h2>

- Start with the ❓ toggles of the last topic you studied, not with rereading it. Answer each one from memory, then open it to check.
- Work through one topic at a time, at your own pace, and move on when you are ready. The pages are already cut into topics.

<h2 color="blue">
📖 While you study
</h2>

- Answer every ❓ question in your head or on paper before you open the toggle. Pulling the answer out yourself does more than reading it.
- When an idea has two examples, say in one line what they have in common. That line is the idea.
- Use the 💡 memory lines for the facts and terms you have to recall exactly.

<h2 color="blue">
🏁 After
</h2>

- Close the page and draw the unit's mind map yourself on paper. Then compare it with the one on the page and add what you missed.
- Go through the flashcards: say the meaning out loud before you open each card.
```

## 🃏 Flashcards

A subject heavy in vocabulary or terms, such as languages, anatomy or law, gets a 🃏 Flashcards section on each notes page, with one card per term the page teaches: every bold yellow key term, and every other word or term the details teach, a table of words included.

- The section goes after the last topic's divider, and before the recap on a single-topic page. A topic added later goes in front of it.
- Its heading is level 2 and blue, like a topic heading, with no priority tag.
- Each card is a plain toggle. The title line is the term, after one emoji for the subject, such as the flag for a language, never ❓, which marks a quiz. Inside: the meaning in bold, an example sentence, and, when a correct one exists, a memory trick in pink after 💡. A sound-alike link to a word the student knows counts. With no correct trick, leave the 💡 line out: never a wrong one.

```text
<h2 color="blue">
🃏 Flashcards
</h2>

<toggle>
🇩🇪 die Prüfung

<b>exam</b> · Ich habe morgen eine Prüfung.

💡 <span color="pink">Sounds like "proofing": you prove what you know.</span>
</toggle>
```

## 📌 Recap

A single-topic page ends with a short recap after the topic's divider, and after the flashcards when there are any: one short line per key idea.

```text
<h2 color="blue">
📌 Recap
</h2>

- Each process gets the CPU for one fixed time quantum; if it is not finished, it goes to the back of the ready queue.
- Round Robin is preemptive, and no process starves.
- Quantum too big → it behaves like FCFS. Quantum too small → the CPU spends its time switching.
- Turnaround = completion − arrival. Waiting = turnaround − burst.
```

## Big requests: batches

When the request is too large for one run, such as a whole course, work in batches:

1. Create the home page first.
2. Write the units in study order, each one completely. Never start a unit you cannot finish in this batch, and never make a unit thinner because others are waiting.
3. At the end of a batch, tell the student which units are done and which are left. Carry on when they say to continue.
4. Write the cheat sheet and study tips last, after the final unit, because the cheat sheet compresses everything.
