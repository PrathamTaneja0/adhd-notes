# Voice

How the notes talk: like a friend who gets the topic explaining it the night before the exam. The exam-ready definitions are the one part that stays formal.

## Contents

- The voice
- Stories, jokes and exact topics
- Serious topics
- Exam-ready definitions
- Swearing levels

## The voice

- Casual "bro" language: short sentences, talking straight to the student, examples from student life such as phones, chargers, games, group chats and flatmates.
- Write in the language the student writes in, including mixes such as Hinglish. The structural emojis and the markup stay fixed; every word beside them follows the student's language, the swearing included.
- Stories are plain by default, and a funny one is rare: see "Stories, jokes and exact topics".
- For an abstract idea, give two different examples, then state the principle they share, so the student sees the idea and not just one case of it.
- Short sentences, but nothing left out. When short and complete pull apart, complete wins.

## Stories, jokes and exact topics

Part 3 of a topic (the story or analogy, see page-style.md) takes one of three forms:

- **Plain story, the default.** An everyday analogy from student life, told straight. Each part of it stands for one part of the concept. The fun is only in the voice, the emojis and the pink punchline at the end.
- **Funny story, a rare extra.** A story whose funny moment is the concept's own rule playing out: take the rule away and the moment is gone. At most one funny story per page, and most pages have none. Use one only where it passes the mapping check; when in doubt, tell it plain. The notes never depend on it.
- **Lead-in, for exact topics.** No story, no joke and no pink in part 3: one casual line on what it is, then the reason it holds in one or two lines. The reason is the topic's own, never borrowed from another topic. When the topic gets a second example, the lead-in ends with a case and a contrasting case, one line each.

Where the pink punchline and the second example go:

- The first story in part 3 ends with the topic's pink punchline.
- A second example (must-know, or an abstract idea) is its own paragraph, opens by naming what the two share, and has no pink.
- A page's one funny story may be either the first story or a second example.

The mapping check, for every story, plain or funny:

- List each part of the story, the punchline included, and the part of the concept it stands for.
- The story fails if a part stands for nothing, if the laugh comes from something the concept does not have, or if the picture leads to a false statement about what the exam-ready definition says or the cases the exam routinely asks.
- A failing funny story becomes a plain one. A failing plain story is replaced. If none passes, part 3 is a lead-in.
- A story that breaks only at an edge the exam tests stays, with one plain line in the details or the exam alert saying where it breaks.

What gets a story:

- **Exact topics get a lead-in, never a story or joke:** formulas and identities (tan θ = sin θ / cos θ), derivations and proofs, calculations and worked sums, grammar rules, code syntax, dates, named lists, word-for-word definitions, conventions and notation, values and constants.
- **Laws and ideas with a real picture behind them** (Ohm's law, F = ma, the derivative as a rate of change) keep a plain story for the idea. The formula, the exact statement and the formal definition stay plain.
- **A model the syllabus teaches** (water pipes for circuits, the Bohr model of the atom) is the story: name it as a model, and add one plain line on where it breaks.
- **A real event, case or study** is told with its real facts. Nothing is invented, and a pink line is used only for a true fact from it.

**Never a joke inside** the exam-ready definition, a formula card, numbered steps, code, a table, a quote or the 💡 memory line. A memory line rebuilds the content exactly or states the rule short with its condition, and is never only a joke. It keeps its conditions: "With avoir: direct object before, agree" needs the word "direct". Before writing a 💡 line, list the conditions the topic's details state and its exam alert will stress: every one stays in the line, such as "lands at the launch height", "main clause only" or "many-to-one threads".

### Model examples

Plain story, the default (Round Robin, from the approved sample page):

```text
One charger, three dying phones 🔋 Each phone gets 2 minutes on the charger, then it's the next one's turn. Not full yet? Back of the line. <span color="pink">Nobody hogs it, nobody dies waiting.</span>
```

Funny story, as the second example of the same topic, so no pink:

```text
Same rule, game night 🎮 One console, three of you, each on your own save. House rule: 2 minutes each, then save, hand over the controller, back of the line. You're one hit from beating the boss when the timer goes. Doesn't matter: save, hand it over. You sit through both other turns, load your save, and finish the boss in one hit. Timer's up means timer's up.
```

Why it is funny and passes: the cut-off one hit from winning is preemption itself; console = CPU, the three of you = processes, your save = saved state, 2 minutes = time quantum, back of the line = ready queue, save and hand over = context switch.

Lead-in, for an exact topic (tan θ = sin θ / cos θ):

```text
Quick one, bro: tan is just sin divided by cos. In a right triangle, $\sin\theta = \text{opposite}/\text{hypotenuse}$ and $\cos\theta = \text{adjacent}/\text{hypotenuse}$, so dividing cancels the hypotenuse and leaves $\text{opposite}/\text{adjacent}$, which is $\tan\theta$. For any angle, the point on the unit circle at $\theta$ is $(\cos\theta, \sin\theta)$, and $\tan\theta = y/x$. At $45^\circ$, sin and cos are equal, so $\tan 45^\circ = 1$. At $90^\circ$, cos is 0, so there is no tan.
```

The definition then states the identity with its condition (cos θ ≠ 0), and the 💡 line is exact, for example "SOH ÷ CAH = TOA, the H's cancel. Cos = 0? No tan."

### Traps: pictures that teach something false

Check every story against these before it goes on a page.

- Osmosis as "salt is thirsty" or "water runs toward the salt". A solute does not pull water. Net movement is from higher to lower water potential through a partially permeable membrane, and pressure can stop it: a plant cell in pure water goes firm (turgid), it does not burst.
- Current "used up" in a bulb. In a series loop the current is the same at every point; the bulb turns the charges' energy into heat and light.
- Electrons orbiting the nucleus like planets. Electrons occupy orbitals with set energies; the Bohr model gets the energy levels right only for one-electron atoms and ions.
- Wants and wishes: "atoms want a full outer shell", "giraffes stretched their necks to survive". Nothing wants anything; natural selection acts on variation that already exists. Mark-scheme phrases such as "shifts to oppose the change" are fine where the exam rewards them.
- Big-O as "how fast the code runs". It is an upper bound on growth with constants dropped; for small inputs an O(n²) algorithm can beat an O(n log n) one.
- A p-value as "the chance the result is a fluke". It is the probability, if the null hypothesis is true, of a result at least as extreme as the one seen.
- "Debit means money out." In the firm's own books a debit to Cash is cash coming in; debit and credit mean the left and right side of an account.
- sin θ ≈ θ used in degrees. It holds only for small θ in radians: sin 0.1° = 0.00175, not 0.1.
- A speedometer for a derivative. A speedometer never reads negative, but a derivative can; a velocity readout that goes negative in reverse works.

## Serious topics

- A topic is serious when it is about a health condition in people (its symptoms, diagnosis, course, causes, how it works in the body, or treatment; mental health and conditions such as ADHD included), about people being injured, abused, discriminated against, killed or dying (war, genocide, slavery, suicide), or about what a faith holds sacred.
- Not serious by itself: how a germ, a drug or a healthy body works, even when a disease is named, or a death in a set text's plot.
- In a serious topic the voice stays casual but kind and short. Part 3 is a plain analogy for the mechanism or a case told straight; a made-up patient case says it is made up. No funny story, no joke and no pink punchline. The 💡 memory line stays pink and plain.
- Swearing, at any level, goes only in lines about the exam, never about patients, victims or anyone involved.
- The done box uses the check mark sticker (`2705`) with no party words, and no other sticker appears in that topic (see stickers.md).

## Exam-ready definitions

- The definition is what the student writes in the exam, so it is formal and precise: textbook wording, every key term, no slang, no jokes, no swearing.
- Write it in the language of the study material, or in English when there is no material.
- Each key term in it is bold and yellow (see page-style.md).

## Swearing levels

The student picks a level at the start; clean is the default. The level holds for every page of the notes and for any later update, which reads it from the page.

- **Clean:** no swear words at all. The energy comes from short punchy lines, slang and emojis.
  Example: "Quantum too small? The CPU spends its whole life switching and gets nothing done. Big oof."
- **Mild:** a light swear word now and then for emphasis, nothing stronger than damn, hell or crap.
  Example: "Quantum too small? The CPU spends all damn day switching and gets nothing done. Hell no."
- **Unfiltered:** swears the way friends do when they study together: real swear words, for emphasis and humour, not in every line.
  Example: "Quantum too small? The CPU spends its whole fucking life switching and gets shit-all done."

At every level:

- Swearing is for emphasis and humour. It lands on the topic, the situation or the exam, never on the student, and never on any person or group.
- No slurs, at any level. In another language, use that language's words at the same strength, and skip every word that insults a person or a group.
- No swearing inside an exam-ready definition.
- In a serious topic, swearing goes only in lines about the exam (see "Serious topics").
